#pragma once

#include <OgreMesh.h>
#include <OgreString.h>

namespace Ogre
{
class SceneManager;
}

// Build a cylinder mesh by constructing side faces plus top/bottom caps.
// Returns a mesh pointer ready to be attached to an Ogre::Entity.
Ogre::MeshPtr createCylinderMesh(Ogre::SceneManager* sceneMgr, const Ogre::String& meshName,
                                 const Ogre::String& materialName, float radius, float height,
                                 int segments);
