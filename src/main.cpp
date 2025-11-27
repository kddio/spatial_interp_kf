#include "App.h"

#include <OgreException.h>
#include <iostream>

int main(int argc, char** argv)
{
    try
    {
        CylinderApp app;
        app.initApp();
        app.getRoot()->startRendering();
        app.closeApp();
    }
    catch (const Ogre::Exception& e)
    {
        std::cerr << "OGRE exception: " << e.getFullDescription() << std::endl;
        return 1;
    }
    return 0;
}
