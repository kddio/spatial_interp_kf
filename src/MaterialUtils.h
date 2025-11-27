#pragma once

#include <OgreColourValue.h>
#include <OgreMaterial.h>
#include <OgreString.h>

// Ensure a default lit material exists. Returns the material pointer.
Ogre::MaterialPtr ensureCylinderMaterial(const Ogre::String& name = "Cylinder/Material");

// Apply a tint to a material if it exists.
void tintMaterial(const Ogre::String& name, const Ogre::ColourValue& color);
