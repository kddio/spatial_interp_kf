#include "CylinderController.h"

#include "CylinderMesh.h"
#include "MaterialUtils.h"

#include <OgreCamera.h>
#include <OgreEntity.h>
#include <OgreMeshManager.h>
#include <OgreSceneManager.h>
#include <OgreSceneNode.h>
#include <OgreSubEntity.h>
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <ctime>

namespace
{
Ogre::String nextMeshName(const std::string& base, int revision)
{
    return base + "#" + std::to_string(revision);
}

float randomUnit()
{
    return static_cast<float>(std::rand()) / static_cast<float>(RAND_MAX);
}
} // namespace

CylinderController::CylinderController(Ogre::SceneManager* sceneMgr, const Ogre::String& materialName)
    : sceneMgr(sceneMgr), materialName(materialName)
{
    std::srand(static_cast<unsigned int>(std::time(nullptr)));
    baseName = "CylinderMesh";

    Ogre::MeshPtr mesh = createCylinderMesh(sceneMgr, nextMeshName(baseName, meshRevision++),
                                            materialName, params.radius, params.height,
                                            params.segments);
    entity = sceneMgr->createEntity(mesh);
    node = sceneMgr->getRootSceneNode()->createChildSceneNode();
    node->attachObject(entity);
    applyRenderMode();
}

void CylinderController::rebuildMesh()
{
    const Ogre::String newMeshName = nextMeshName(baseName, meshRevision++);
    Ogre::MeshPtr mesh =
        createCylinderMesh(sceneMgr, newMeshName, materialName, params.radius, params.height,
                           params.segments);

    const Ogre::String oldName = entity->getMesh()->getName();
    entity->setMesh(mesh);

    // Clean up old mesh if unused.
    if (Ogre::MeshManager::getSingleton().resourceExists(oldName))
    {
        Ogre::MeshManager::getSingleton().remove(oldName);
    }
    applyRenderMode();
}

void CylinderController::applyRenderMode()
{
    const Ogre::PolygonMode mode = params.wireframe ? Ogre::PM_WIREFRAME : Ogre::PM_SOLID;
    for (unsigned int i = 0; i < entity->getNumSubEntities(); ++i)
    {
        entity->getSubEntity(i)->setPolygonMode(mode);
    }
}

void CylinderController::update(const Ogre::FrameEvent& evt)
{
    timeAccumulator += evt.timeSinceLastFrame;
    if (params.autoSpin)
    {
        node->yaw(Ogre::Degree(20.0f * evt.timeSinceLastFrame));
        node->roll(Ogre::Degree(10.0f * evt.timeSinceLastFrame));
    }

    // Subtle bobbing motion to add life.
    const float bob = std::sin(timeAccumulator * 1.5f) * 0.05f;
    node->setPosition(0.0f, bob, 0.0f);
}

void CylinderController::adjustRadius(float delta)
{
    params.radius = std::max(0.1f, params.radius + delta);
    rebuildMesh();
}

void CylinderController::adjustHeight(float delta)
{
    params.height = std::max(0.1f, params.height + delta);
    rebuildMesh();
}

void CylinderController::adjustSegments(int delta)
{
    params.segments = std::max(3, params.segments + delta);
    rebuildMesh();
}

void CylinderController::toggleWireframe()
{
    params.wireframe = !params.wireframe;
    applyRenderMode();
}

void CylinderController::toggleAutoSpin()
{
    params.autoSpin = !params.autoSpin;
}

void CylinderController::randomizeColor()
{
    const float r = 0.3f + 0.7f * randomUnit();
    const float g = 0.3f + 0.7f * randomUnit();
    const float b = 0.3f + 0.7f * randomUnit();
    tintMaterial(materialName, Ogre::ColourValue(r, g, b, 1.0f));
}
