#pragma once

#include <OgreFrameListener.h>
#include <OgreSceneNode.h>
#include <OgreString.h>
#include <string>

class CylinderController
{
public:
    struct Params
    {
        float radius = 1.0f;
        float height = 2.0f;
        int segments = 64;
        bool wireframe = false;
        bool autoSpin = true;
    };

    CylinderController(Ogre::SceneManager* sceneMgr, const Ogre::String& materialName);

    void update(const Ogre::FrameEvent& evt);

    void adjustRadius(float delta);
    void adjustHeight(float delta);
    void adjustSegments(int delta);
    void toggleWireframe();
    void toggleAutoSpin();
    void randomizeColor();

    const Params& getParams() const { return params; }

private:
    void rebuildMesh();
    void applyRenderMode();

    Ogre::SceneManager* sceneMgr = nullptr;
    Ogre::Entity* entity = nullptr;
    Ogre::SceneNode* node = nullptr;
    Params params{};
    std::string baseName;
    int meshRevision = 0;
    Ogre::String materialName;
    float timeAccumulator = 0.0f;
};
