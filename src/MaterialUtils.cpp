#include "MaterialUtils.h"

#include <OgreMaterialManager.h>
#include <OgreResourceGroupManager.h>

Ogre::MaterialPtr ensureCylinderMaterial(const Ogre::String& name)
{
    Ogre::MaterialPtr mat = Ogre::MaterialManager::getSingleton().getByName(name);
    if (!mat)
    {
        mat = Ogre::MaterialManager::getSingleton().create(
            name, Ogre::ResourceGroupManager::DEFAULT_RESOURCE_GROUP_NAME);
        Ogre::Technique* tech = mat->getTechnique(0);
        Ogre::Pass* pass = tech->getPass(0);
        pass->setDiffuse(0.35f, 0.7f, 0.9f, 1.0f);
        pass->setAmbient(0.2f, 0.2f, 0.2f);
        pass->setSpecular(0.8f, 0.9f, 1.0f, 32.0f);
        pass->setLightingEnabled(true);
    }
    return mat;
}

void tintMaterial(const Ogre::String& name, const Ogre::ColourValue& color)
{
    Ogre::MaterialPtr mat = Ogre::MaterialManager::getSingleton().getByName(name);
    if (mat)
    {
        Ogre::Technique* tech = mat->getTechnique(0);
        Ogre::Pass* pass = tech->getPass(0);
        pass->setDiffuse(color);
        pass->setAmbient(color * 0.4f);
    }
}
