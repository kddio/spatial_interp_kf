#pragma once

#include "CylinderController.h"

#include <OgreApplicationContext.h>
#include <OgreBitesConfigDialog.h>
#include <OgreCameraMan.h>
#include <OgreFrameListener.h>
#include <OgreTrays.h>
#include <memory>

namespace Ogre
{
class SceneManager;
}

class CylinderApp : public OgreBites::ApplicationContext,
                    public OgreBites::InputListener,
                    public Ogre::FrameListener
{
public:
    CylinderApp();
    ~CylinderApp() override = default;

    void setup() override;
    bool keyPressed(const OgreBites::KeyboardEvent& evt) override;
    bool frameRenderingQueued(const Ogre::FrameEvent& evt) override;

private:
    void updateOverlay();
    void setupScene(Ogre::SceneManager* scnMgr);

    std::unique_ptr<OgreBites::CameraMan> cameraMan;
    std::unique_ptr<OgreBites::TrayManager> trayMgr;
    OgreBites::Label* statsLabel = nullptr;
    Ogre::SceneManager* scnMgr = nullptr;
    std::unique_ptr<CylinderController> controller;
    Ogre::String materialName = "Cylinder/Material";
};
