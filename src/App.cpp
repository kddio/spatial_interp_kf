#include "App.h"

#include "CylinderMesh.h"
#include "MaterialUtils.h"

#include <OgreCamera.h>
#include <OgreLight.h>
#include <OgreRTShaderSystem.h>
#include <OgreRenderWindow.h>
#include <OgreResourceGroupManager.h>
#include <sstream>

CylinderApp::CylinderApp() : OgreBites::ApplicationContext("CylinderApp") {}

void CylinderApp::setup()
{
    OgreBites::ApplicationContext::setup();
    addInputListener(this);

    scnMgr = getRoot()->createSceneManager();
    scnMgr->addRenderQueueListener(getOverlaySystem());

    // Enable RTShader so fixed-function materials work on modern render systems.
    if (!Ogre::RTShader::ShaderGenerator::initialize())
    {
        OGRE_EXCEPT(Ogre::Exception::ERR_INTERNAL_ERROR, "RTShader init failed", "CylinderApp::setup");
    }
    Ogre::RTShader::ShaderGenerator::getSingleton().addSceneManager(scnMgr);

    ensureCylinderMaterial(materialName);
    setupScene(scnMgr);

    trayMgr = std::make_unique<OgreBites::TrayManager>("HUD", getRenderWindow());
    trayMgr->hideCursor();
    addInputListener(trayMgr.get());

    statsLabel =
        trayMgr->createLabel(OgreBites::TL_TOPLEFT, "Stats", "Cylinder Parameters", 260);
    trayMgr->createLabel(OgreBites::TL_TOPLEFT, "Controls", "Controls: Q/E radius | W/S height | A/D segs | R wireframe | Space spin | C tint | Esc quit",
                         640);

    getRoot()->addFrameListener(this);
    updateOverlay();
}

void CylinderApp::setupScene(Ogre::SceneManager* scnMgrIn)
{
    Ogre::Light* light = scnMgrIn->createLight("MainLight");
    Ogre::SceneNode* lightNode = scnMgrIn->getRootSceneNode()->createChildSceneNode();
    lightNode->setPosition(50, 50, 50);
    lightNode->attachObject(light);

    Ogre::Camera* cam = scnMgrIn->createCamera("MainCam");
    cam->setNearClipDistance(0.1f);
    cam->setAutoAspectRatio(true);
    cam->setPosition(0, 0, 8);
    cam->lookAt(Ogre::Vector3::ZERO, Ogre::Node::TransformSpace::TS_WORLD);

    Ogre::SceneNode* camNode = scnMgrIn->getRootSceneNode()->createChildSceneNode();
    camNode->attachObject(cam);
    getRenderWindow()->addViewport(cam);

    cameraMan = std::make_unique<OgreBites::CameraMan>(camNode);
    cameraMan->setTopSpeed(20.0f);
    addInputListener(cameraMan.get());

    controller = std::make_unique<CylinderController>(scnMgrIn, materialName);
}

bool CylinderApp::keyPressed(const OgreBites::KeyboardEvent& evt)
{
    switch (evt.keysym.sym)
    {
    case OgreBites::SDLK_ESCAPE:
        getRoot()->queueEndRendering();
        break;
    case OgreBites::SDLK_q:
        controller->adjustRadius(0.1f);
        break;
    case OgreBites::SDLK_e:
        controller->adjustRadius(-0.1f);
        break;
    case OgreBites::SDLK_w:
        controller->adjustHeight(0.1f);
        break;
    case OgreBites::SDLK_s:
        controller->adjustHeight(-0.1f);
        break;
    case OgreBites::SDLK_a:
        controller->adjustSegments(4);
        break;
    case OgreBites::SDLK_d:
        controller->adjustSegments(-4);
        break;
    case OgreBites::SDLK_r:
        controller->toggleWireframe();
        break;
    case OgreBites::SDLK_SPACE:
        controller->toggleAutoSpin();
        break;
    case OgreBites::SDLK_c:
        controller->randomizeColor();
        break;
    default:
        break;
    }

    updateOverlay();
    return true;
}

bool CylinderApp::frameRenderingQueued(const Ogre::FrameEvent& evt)
{
    controller->update(evt);
    return true;
}

void CylinderApp::updateOverlay()
{
    if (!statsLabel)
    {
        return;
    }
    const auto& p = controller->getParams();
    std::ostringstream ss;
    ss << "radius: " << p.radius << "\n"
       << "height: " << p.height << "\n"
       << "segments: " << p.segments << "\n"
       << "wireframe: " << (p.wireframe ? "on" : "off") << "\n"
       << "auto spin: " << (p.autoSpin ? "on" : "off");
    statsLabel->setCaption(ss.str());
}
