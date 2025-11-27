#include "CylinderMesh.h"

#include <OgreException.h>
#include <OgreManualObject.h>
#include <OgreMath.h>
#include <OgreSceneManager.h>
#include <cmath>

namespace
{
// Compute UVs for cap vertices, mapping the circle to [0,1] range.
Ogre::Vector2 capUV(float x, float z, float radius)
{
    return {0.5f + x * 0.5f / radius, 0.5f + z * 0.5f / radius};
}
} // namespace

Ogre::MeshPtr createCylinderMesh(Ogre::SceneManager* sceneMgr, const Ogre::String& meshName,
                                 const Ogre::String& materialName, float radius, float height,
                                 int segments)
{
    if (!sceneMgr)
    {
        OGRE_EXCEPT(Ogre::Exception::ERR_INVALID_STATE, "Scene manager is null", "createCylinderMesh");
    }
    if (segments < 3)
    {
        OGRE_EXCEPT(Ogre::Exception::ERR_INVALIDPARAMS,
                    "Cylinder requires at least 3 segments", "createCylinderMesh");
    }

    const float halfHeight = height * 0.5f;
    const float invSegments = 1.0f / static_cast<float>(segments);
    const float deltaAngle = Ogre::Math::TWO_PI * invSegments;

    Ogre::ManualObject* manual = sceneMgr->createManualObject(meshName + "/manual");
    manual->begin(materialName, Ogre::RenderOperation::OT_TRIANGLE_LIST);

    // Side vertices (duplicated for top/bottom to keep proper normals and UVs).
    for (int i = 0; i <= segments; ++i)
    {
        const float angle = deltaAngle * static_cast<float>(i);
        const float x = std::cos(angle) * radius;
        const float z = std::sin(angle) * radius;
        const float u = static_cast<float>(i) * invSegments;

        manual->position(x, halfHeight, z);
        manual->normal(x, 0.0f, z);
        manual->textureCoord(u, 0.0f);

        manual->position(x, -halfHeight, z);
        manual->normal(x, 0.0f, z);
        manual->textureCoord(u, 1.0f);
    }

    // Side indices.
    for (int i = 0; i < segments; ++i)
    {
        const int top = i * 2;
        const int bottom = top + 1;
        const int nextTop = top + 2;
        const int nextBottom = bottom + 2;

        manual->triangle(top, nextBottom, bottom);
        manual->triangle(top, nextTop, nextBottom);
    }

    // Top cap center.
    const unsigned int topCenter = manual->getCurrentVertexCount();
    manual->position(0.0f, halfHeight, 0.0f);
    manual->normal(0.0f, 1.0f, 0.0f);
    manual->textureCoord(0.5f, 0.5f);

    // Top cap ring vertices.
    for (int i = 0; i < segments; ++i)
    {
        const float angle = deltaAngle * static_cast<float>(i);
        const float x = std::cos(angle) * radius;
        const float z = std::sin(angle) * radius;
        const Ogre::Vector2 uv = capUV(x, z, radius);

        manual->position(x, halfHeight, z);
        manual->normal(0.0f, 1.0f, 0.0f);
        manual->textureCoord(uv.x, uv.y);
    }

    // Top cap indices (fan).
    for (int i = 0; i < segments; ++i)
    {
        const unsigned int current = topCenter + 1 + i;
        const unsigned int next = topCenter + 1 + ((i + 1) % segments);
        manual->triangle(topCenter, current, next);
    }

    // Bottom cap center.
    const unsigned int bottomCenter = manual->getCurrentVertexCount();
    manual->position(0.0f, -halfHeight, 0.0f);
    manual->normal(0.0f, -1.0f, 0.0f);
    manual->textureCoord(0.5f, 0.5f);

    // Bottom cap ring vertices.
    for (int i = 0; i < segments; ++i)
    {
        const float angle = deltaAngle * static_cast<float>(i);
        const float x = std::cos(angle) * radius;
        const float z = std::sin(angle) * radius;
        const Ogre::Vector2 uv = capUV(x, z, radius);

        manual->position(x, -halfHeight, z);
        manual->normal(0.0f, -1.0f, 0.0f);
        manual->textureCoord(uv.x, uv.y);
    }

    // Bottom cap indices (clockwise to face downward).
    for (int i = 0; i < segments; ++i)
    {
        const unsigned int current = bottomCenter + 1 + i;
        const unsigned int next = bottomCenter + 1 + ((i + 1) % segments);
        manual->triangle(bottomCenter, next, current);
    }

    manual->end();

    Ogre::MeshPtr mesh = manual->convertToMesh(meshName);
    sceneMgr->destroyManualObject(manual);
    return mesh;
}
