---
title: "pyside6-balsam(1)"
name: "pyside6-balsam"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyside6-balsam/"
description: "pyside6-balsam – balsam"
---

<p>pyside6-balsam – balsam</p> <h2>SYNOPSIS</h2>
<pre><code>balsam [options] sourceFilename</code></pre><h2>DESCRIPTION</h2>
<p>Converts graphical assets to a runtime format for use with Qt Quick 3D</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Displays help on commandline options.</dd> 
<dt><b>--help-all</b></dt> 
<dd>Displays help, including generic Qt options.</dd> 
<dt><b>--outputPath</b>, <b>-o</b> &lt;outputPath&gt;</dt> 
<dd>Sets the location to place the generated file(s). Default is the current directory</dd> 
<dt><b>--no-plugins</b></dt> 
<dd>Disable assetimporter plugin loading, only considers built-ins</dd> 
<dt><b>-f</b>, <b>--options-file</b> &lt;file&gt;</dt> 
<dd>Load options from &lt;file&gt;</dd> 
<dt><b>--preTransformVertices</b></dt> 
<dd>Removes the node graph and pre-transforms all vertices with the local transformation matrices of their nodes.</dd>
</dl>
<p><b>--disable-generateNormals</b></p>
<p><b>--disable-fixInfacingNormals</b></p>
<p><b>--disable-fbxPreservePivots</b></p>
<dl> 
<dt><b>--generateMeshLevelsOfDetail</b></dt> 
<dd>When possible, create mesh Levels of Detail by automatically simplifying the source mesh</dd> 
<dt><b>--generateMipMaps</b></dt> 
<dd>Force all imported texture components to generate mip maps for mip map texture filtering</dd>
</dl>
<p><b>--recalculateLodNormalsMergeAngle</b> &lt;recalculateLodN Maximum angle in degrees</p>
<dl> 
<dt>ormalsMergeAngle&gt;</dt> 
<dd>to consider for normal smoothing/merging</dd>
</dl>
<p><b>--disable-removeComponentAnimations</b></p>
<p><b>--disable-useFloatJointIndices</b></p>
<dl> 
<dt><b>--removeComponentUVs</b></dt> 
<dd>Removes any UV components from meshes.</dd> 
<dt><b>--removeComponentColors</b></dt> 
<dd>Removes any Color components from meshes.</dd>
</dl>
<p><b>--disable-removeComponentBoneWeights</b></p>
<dl> 
<dt><b>--joinIdenticalVertices</b></dt> 
<dd>Identifies and joins identical vertex data sets within all imported meshes.</dd>
</dl>
<p><b>--disable-findDegenerates</b></p>
<p><b>--disable-findInstances</b></p>
<p><b>--disable-designStudioWorkarounds</b></p>
<dl> 
<dt><b>--globalScale</b></dt> 
<dd>This step will perform a global scale of the model.</dd> 
<dt><b>--calculateTangentSpace</b></dt> 
<dd>Calculates the tangents and bitangents for the imported meshes.</dd>
</dl>
<p><b>--disable-removeComponentColors</b></p>
<dl> 
<dt><b>--transformUVCoordinates</b></dt> 
<dd>This step applies per-texture UV transformations and bakes them into stand-alone vtexture coordinate channels.</dd>
</dl>
<p><b>--disable-preTransformVertices</b></p>
<p><b>--disable-generateMipMaps</b></p>
<p><b>--disable-dropNormals</b></p>
<p><b>--disable-useBinaryKeyframes</b></p>
<p><b>--disable-calculateTangentSpace</b></p>
<dl> 
<dt><b>--removeComponentBoneWeights</b></dt> 
<dd>Removes any bone weights from meshes.</dd>
</dl>
<p><b>--disable-generateSmoothNormals</b></p>
<dl> 
<dt><b>--dropNormals</b></dt> 
<dd>Drops normals for all faces of all meshes.</dd> 
<dt><b>--designStudioWorkarounds</b></dt> 
<dd>Enable options that are needed to create Design Studio compatible components.</dd> 
<dt><b>--removeRedundantMaterials</b></dt> 
<dd>Searches for redundant/unreferenced materials and removes them.</dd>
</dl>
<p><b>--disable-removeComponentNormals</b></p>
<p><b>--disable-optimizeGraph</b></p>
<dl> 
<dt><b>--removeComponentNormals</b></dt> 
<dd>Removes Normal component from meshes.</dd> 
<dt><b>--improveCacheLocality</b></dt> 
<dd>Reorders triangles for better vertex cache locality.</dd>
</dl>
<p><b>--disable-removeRedundantMaterials</b></p>
<p><b>--disable-globalScale</b></p>
<p><b>--disable-generateMeshLevelsOfDetail</b></p>
<dl> 
<dt><b>--globalScaleValue</b> &lt;globalScaleValue&gt;</dt> 
<dd>Global Scale factor.</dd>
</dl>
<p><b>--disable-manualAnimations</b></p>
<dl> 
<dt><b>--findDegenerates</b></dt> 
<dd>This step searches all meshes for degenerate primitives and converts them to proper lines or points.</dd> 
<dt><b>--fbxPreservePivots</b></dt> 
<dd>Set whether the fbx importer will preserve pivot points (as extra nodes)</dd> 
<dt><b>--removeComponentAnimations</b></dt> 
<dd>Removes any animation components from meshes.</dd> 
<dt><b>--generateNormals</b></dt> 
<dd>Generates normals for all faces of all meshes</dd> 
<dt><b>--findInvalidData</b></dt> 
<dd>This step searches all meshes for invalid data, such as zeroed normal vectors or invalid UV coords and removes/fixes them. This is intended to get rid of some common exporter errors.</dd> 
<dt><b>--generateSmoothNormals</b></dt> 
<dd>Generates smooth normals for all vertices in the mesh.</dd>
</dl>
<p><b>--disable-joinIdenticalVertices</b></p>
<dl> 
<dt><b>--removeComponentTangentsAndBitangents</b></dt> 
<dd>Removes Tangents and Bitangents components from meshes.</dd>
</dl>
<p><b>--disable-splitLargeMeshes</b></p>
<p><b>--disable-findInvalidData</b></p>
<dl> 
<dt><b>--removeComponentTextures</b></dt> 
<dd>Removes any embedded texture components from meshes.</dd> 
<dt><b>--findInstances</b></dt> 
<dd>This step searches for duplicate meshes and replaces them with references to the first mesh.</dd>
</dl>
<p><b>--disable-removeComponentTextures</b></p>
<p><b>--disable-removeComponentTangentsAndBitangents</b></p>
<dl> 
<dt><b>--splitLargeMeshes</b></dt> 
<dd>Splits large meshes into smaller sub-meshes.</dd> 
<dt><b>--optimizeGraph</b></dt> 
<dd>A postprocessing step to optimize the scene hierarchy.</dd>
</dl>
<p><b>--disable-transformUVCoordinates</b></p>
<p><b>--disable-recalculateLodNormals</b></p>
<p><b>--disable-optimizeMeshes</b></p>
<dl> 
<dt><b>--recalculateLodNormals</b></dt> 
<dd>Calculate new normals when necessary for Generated Mesh Levels of detail</dd>
</dl>
<p><b>--disable-expandValueComponents</b></p>
<dl> 
<dt><b>--useFloatJointIndices</b></dt> 
<dd>Stores joint indices as floating point numbers for GLES 2.0.</dd>
</dl>
<p><b>--recalculateLodNormalsSplitAngle</b> &lt;recalculateLodN Maximum angle in degrees</p>
<dl> 
<dt>ormalsSplitAngle&gt;</dt> 
<dd>to consider for normal spliting, which creates new vertex data</dd> 
<dt><b>--manualAnimations</b></dt> 
<dd>No TimelineAnimations are generated for Timelines so that they can be manually controlled</dd> 
<dt><b>--fixInfacingNormals</b></dt> 
<dd>Tries to determine which meshes have normal vectors that are facing inwards and inverts them.</dd>
</dl>
<p><b>--disable-removeComponentUVs</b></p>
<p><b>--disable-improveCacheLocality</b></p>
<dl> 
<dt><b>--useBinaryKeyframes</b></dt> 
<dd>Record keyframe data as binary files</dd> 
<dt><b>--optimizeMeshes</b></dt> 
<dd>A postprocessing step to reduce the number of meshes.</dd> 
<dt><b>--expandValueComponents</b></dt> 
<dd>When enabled value types like vector3d and quaternion will be expanded.</dd>
</dl> <h3>Arguments:</h3>
<dl> 
<dt>sourceFilename</dt> 
<dd>Asset file to be imported</dd>
</dl>
