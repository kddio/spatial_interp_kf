cmake_minimum_required(VERSION 3.14)
project(OgreCylinder LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(OGRE CONFIG COMPONENTS Bites RTShaderSystem Overlay REQUIRED)

add_executable(cylinder
    src/main.cpp
    src/App.cpp
    src/CylinderMesh.cpp
    src/CylinderController.cpp
    src/MaterialUtils.cpp
)

target_link_libraries(cylinder PRIVATE
    OGRE::Bites
    OGRE::RTShaderSystem
    OGRE::Overlay
    OGRE::OgreMain
)

target_compile_definitions(cylinder PRIVATE
    OGRE_RESOURCEMANAGER_STRICT=1
)
