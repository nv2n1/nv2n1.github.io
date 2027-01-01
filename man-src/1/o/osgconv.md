---
title: "osgconv(1)"
name: "osgconv"
section: "1"
letter: "o"
url: "/docs/linux/man/1-osgconv/"
description: "osgconv – Convert between file formats parsed by OSG."
---

<p>osgconv – Convert between file formats parsed by OSG.</p> <h2>DESCRIPTION</h2> <h3>usage:</h3>
<dl> 
 
<dd>obj-x86_64-linux-gnu/bin/osgconv [options] infile1 [infile2 ...] outfile</dd>
</dl> <h3>environment:</h3>
<dl> 
<dt>OSG_ASSIGN_PBO_TO_IMAGES &lt;ON/OFF&gt;</dt> 
<dd>Set whether PixelBufferObjects should be assigned to Images to aid download to the GPU.</dd> 
<dt>OSG_BUFFER_OBJECT_POOL_SIZE &lt;int&gt;</dt> 
<dd>Set the hint for the size of the vertex buffer object pool to manage.</dd> 
<dt>OSG_BUILD_KDTREES on/off</dt> 
<dd>Enable/disable the automatic building of KdTrees for each loaded Geometry.</dd> 
<dt>OSG_COMPILE_CONTEXTS &lt;mode&gt;</dt> 
<dd>OFF | ON Disable/enable the use of background compiled contexts and threads.</dd> 
<dt>OSG_COMPUTE_NEAR_FAR_MODE &lt;mode&gt;</dt> 
<dd>DO_NOT_COMPUTE_NEAR_FAR | COMPUTE_NEAR_FAR_USING_BOUNDING_VOLUMES | COMPUTE_NEAR_FAR_USING_PRIMITIVES</dd> 
<dt>OSG_CONFIG_FILE &lt;filename&gt;</dt> 
<dd>Specify a viewer configuration file to load by default.</dd> 
<dt>OSG_DATABASE_PAGER_DRAWABLE &lt;mode&gt;</dt> 
<dd>Set the drawable policy for setting of loaded drawable to specified type. mode can be one of DoNotModify, DisplayList, VBO or VertexArrays&gt;.</dd> 
<dt>OSG_DATABASE_PAGER_PRIORITY &lt;mode&gt;</dt> 
<dd>Set the thread priority to DEFAULT, MIN, LOW, NOMINAL, HIGH or MAX.</dd> 
<dt>OSG_DEFAULT_BIN_SORT_MODE &lt;type&gt;</dt> 
<dd>SORT_BY_STATE | SORT_BY_STATE_THEN_FRONT_TO_BACK | SORT_FRONT_TO_BACK | SORT_BACK_TO_FRONT</dd> 
<dt>OSG_DISPLAY_TYPE &lt;type&gt;</dt> 
<dd>MONITOR | POWERWALL | REALITY_CENTER | HEAD_MOUNTED_DISPLAY</dd> 
<dt>OSG_DO_PRE_COMPILE &lt;ON/OFF&gt;</dt> 
<dd>Switch on or off the pre compile of OpenGL object database pager.</dd> 
<dt>OSG_EYE_SEPARATION &lt;float&gt;</dt> 
<dd>Physical distance between eyes.</dd> 
<dt>OSG_FBO_POOL_SIZE &lt;int&gt;</dt> 
<dd>Set the hint for the size of the frame buffer object pool to manage.</dd> 
<dt>OSG_FILE_PATH &lt;path&gt;[:path]..</dt> 
<dd>Paths for locating datafiles</dd> 
<dt>OSG_FORCE_TEXTURE_DOWNLOAD &lt;ON/OFF&gt;</dt> 
<dd>should the texture compiles be forced to download using a dummy Geometry.</dd> 
<dt>OSG_GL_CONTEXT_FLAGS &lt;uint&gt;</dt> 
<dd>Set the hint for the GL context flags to use when creating contexts.</dd> 
<dt>OSG_GL_CONTEXT_PROFILE_MASK &lt;uint&gt;</dt> 
<dd>Set the hint for the GL context profile mask to use when creating contexts.</dd> 
<dt>OSG_GL_CONTEXT_VERSION &lt;major.minor&gt;</dt> 
<dd>Set the hint for the GL version to create contexts for.</dd> 
<dt>OSG_GL_ERROR_CHECKING &lt;type&gt;</dt> 
<dd>ONCE_PER_ATTRIBUTE | ON | on enables fine grained checking, ONCE_PER_FRAME enables coarse grained checking</dd> 
<dt>OSG_GL_EXTENSION_DISABLE &lt;value&gt;</dt> 
<dd>Use space deliminarted list of GL extensions to disable associated GL extensions</dd> 
<dt>OSG_GL_TEXTURE_STORAGE</dt> 
<dd>ON|OFF or ENABLE|DISABLE, Enables/disables usage of glTexStorage for textures where supported, default is ENABLED.</dd> 
<dt>OSG_IMPLICIT_BUFFER_ATTACHMENT_RENDER_MASK</dt> 
<dd>OFF | DEFAULT | [~]COLOR | [~]DEPTH | [~]STENCIL. Substitute missing buffer attachments for render FBO.</dd> 
<dt>OSG_IMPLICIT_BUFFER_ATTACHMENT_RESOLVE_MASK</dt> 
<dd>OFF | DEFAULT | [~]COLOR | [~]DEPTH | [~]STENCIL. Substitute missing buffer attachments for resolve FBO.</dd> 
<dt>OSG_KEYSTONE ON | OFF</dt> 
<dd>Specify the hint to whether the viewer should set up keystone correction.</dd> 
<dt>OSG_KEYSTONE_FILES &lt;filename&gt;[:filename]..</dt> 
<dd>Specify filenames of keystone parameter files. Under Windows use ; to deliminate files, otherwise use :</dd> 
<dt>OSG_LIBRARY_PATH &lt;path&gt;[:path]..</dt> 
<dd>Paths for locating libraries/ plugins</dd> 
<dt>OSG_MAXIMUM_OBJECTS_TO_COMPILE_PER_FRAME &lt;int&gt;</dt> 
<dd>maximum number of OpenGL objects to compile per frame in database pager.</dd> 
<dt>OSG_MAX_NUMBER_OF_GRAPHICS_CONTEXTS &lt;int&gt;</dt> 
<dd>Maximum number of graphics contexts to be used with applications.</dd> 
<dt>OSG_MAX_PAGEDLOD &lt;num&gt;</dt> 
<dd>Set the target maximum number of PagedLOD to maintain.</dd> 
<dt>OSG_MAX_TEXTURE_SIZE</dt> 
<dd>Set the maximum size of textures.</dd> 
<dt>OSG_MAX_TEXTURE_SIZE &lt;value&gt;</dt> 
<dd>Clamp the maximum GL texture size to specified value.</dd> 
<dt>OSG_MENUBAR_BEHAVIOR &lt;behavior&gt;</dt> 
<dd>OSX Only : Specify the behavior of the menubar (AUTO_HIDE, FORCE_HIDE, FORCE_SHOW)</dd> 
<dt>OSG_MINIMUM_COMPILE_TIME_PER_FRAME &lt;float&gt;</dt> 
<dd>minimum compile time alloted to compiling OpenGL objects per frame in database pager.</dd> 
<dt>OSG_MULTI_SAMPLES &lt;int&gt;</dt> 
<dd>Set the hint for the number of samples to use when multi-sampling.</dd> 
<dt>OSG_NEAR_FAR_RATIO &lt;float&gt;</dt> 
<dd>Set the ratio between near and far planes - must greater than 0.0 but less than 1.0.</dd> 
<dt>OSG_NOTIFY_LEVEL &lt;mode&gt;</dt> 
<dd>FATAL | WARN | NOTICE | DEBUG_INFO | DEBUG_FP | DEBUG | INFO | ALWAYS</dd> 
<dt>OSG_NUM_DATABASE_THREADS &lt;int&gt;</dt> 
<dd>Set the hint for the total number of threads to set up in the DatabasePager.</dd> 
<dt>OSG_NUM_HTTP_DATABASE_THREADS &lt;int&gt;</dt> 
<dd>Set the hint for the total number of threads dedicated to http requests to set up in the DatabasePager.</dd> 
<dt>OSG_NvOptimusEnablement &lt;value&gt;</dt> 
<dd>Set the hint to NvOptimus of whether to enable it or not, set 1 to enable, 0 to disable</dd> 
<dt>OSG_OPTIMIZER &quot;&lt;type&gt; [&lt;type&gt;]&quot;</dt> 
<dd>OFF | DEFAULT | FLATTEN_STATIC_TRANSFORMS | FLATTEN_STATIC_TRANSFORMS_DUPLICATING_SHARED_SUBGRAPHS | REMOVE_REDUNDANT_NODES | COMBINE_ADJACENT_LODS | SHARE_DUPLICATE_STATE | MERGE_GEOMETRY | MERGE_GEODES | SPATIALIZE_GROUPS | COPY_SHARED_NODES | OPTIMIZE_TEXTURE_SETTINGS | REMOVE_LOADED_PROXY_NODES | TESSELLATE_GEOMETRY | CHECK_GEOMETRY | FLATTEN_BILLBOARDS | TEXTURE_ATLAS_BUILDER | STATIC_OBJECT_DETECTION | INDEX_MESH | VERTEX_POSTTRANSFORM | VERTEX_PRETRANSFORM | BUFFER_OBJECT_SETTINGS</dd> 
<dt>OSG_RUN_FRAME_COUNT</dt> 
<dd>Set the maximum number of frames to run the viewer run method.</dd> 
<dt>OSG_RUN_FRAME_SCHEME</dt> 
<dd>Frame rate manage scheme that viewer run should use, ON_DEMAND or CONTINUOUS (default).</dd> 
<dt>OSG_RUN_MAX_FRAME_RATE</dt> 
<dd>Set the maximum number of frame as second that viewer run. 0.0 is default and disables an frame rate capping.</dd> 
<dt>OSG_SCREEN &lt;value&gt;</dt> 
<dd>Set the default screen that windows should open up on.</dd> 
<dt>OSG_SCREEN_DISTANCE &lt;float&gt;</dt> 
<dd>Physical distance between eyes and screen.</dd> 
<dt>OSG_SCREEN_HEIGHT &lt;float&gt;</dt> 
<dd>Physical screen height.</dd> 
<dt>OSG_SCREEN_WIDTH &lt;float&gt;</dt> 
<dd>Physical screen width.</dd> 
<dt>OSG_SERIALIZE_DRAW_DISPATCH &lt;mode&gt;</dt> 
<dd>OFF | ON Disable/enable the use of a mutex to serialize the draw dispatch when there are multiple graphics threads.</dd> 
<dt>OSG_SPLIT_STEREO_AUTO_ADJUST_ASPECT_RATIO &lt;mode&gt;</dt> 
<dd>OFF | ON Default to OFF to compenstate for the compression of the aspect ratio when viewing in split screen stereo. Note, if you are setting fovx and fovy explicityly OFF should be used.</dd> 
<dt>OSG_SPLIT_STEREO_HORIZONTAL_EYE_MAPPING &lt;mode&gt;</dt> 
<dd>LEFT_EYE_LEFT_VIEWPORT | LEFT_EYE_RIGHT_VIEWPORT</dd> 
<dt>OSG_SPLIT_STEREO_HORIZONTAL_SEPARATION &lt;float&gt;</dt> 
<dd>Number of pixels between viewports.</dd> 
<dt>OSG_SPLIT_STEREO_VERTICAL_EYE_MAPPING &lt;mode&gt;</dt> 
<dd>LEFT_EYE_TOP_VIEWPORT | LEFT_EYE_BOTTOM_VIEWPORT</dd> 
<dt>OSG_SPLIT_STEREO_VERTICAL_SEPARATION &lt;float&gt;</dt> 
<dd>Number of pixels between viewports.</dd>
<dd>OSG_STEREO &lt;mode&gt; OFF | ON OSG_STEREO_MODE &lt;mode&gt;</dd></dl>
<dl> 
<dt>QUAD_BUFFER | ANAGLYPHIC | HORIZONTAL_SPLIT | VERTICAL_SPLIT</dt> 
<dd>| LEFT_EYE | RIGHT_EYE | VERTICAL_INTERLACE | HORIZONTAL_INTERLACE</dd> 
<dt>OSG_SWAP_METHOD &lt;method&gt;</dt> 
<dd>DEFAULT | EXCHANGE | COPY | UNDEFINED. Select preferred swap method.</dd> 
<dt>OSG_TEXTURE_POOL_SIZE &lt;int&gt;</dt> 
<dd>Set the hint for the size of the texture pool to manage.</dd> 
<dt>OSG_TEXT_SHADER_TECHNIQUE &lt;value&gt;</dt> 
<dd>Set the defafult osgText::ShaderTechnique. ALL_FEATURES | ALL | GREYSCALE | SIGNED_DISTANCE_FIELD | SDF | NO_TEXT_SHADER | NONE</dd> 
<dt>OSG_THREADING &lt;value&gt;</dt> 
<dd>Set the threading model using by Viewer, &lt;value&gt; can be SingleThreaded, CullDrawThreadPerContext, DrawThreadPerContext or CullThreadPerCameraDrawThreadPerContext.</dd> 
<dt>OSG_USE_SCENEVIEW_FOR_STEREO &lt;mode&gt;</dt> 
<dd>OFF | ON Disable/enable the hint to use osgUtil::SceneView to implement stereo when required..</dd> 
<dt>OSG_VERTEX_BUFFER_HINT &lt;value&gt;</dt> 
<dd>Set the hint to what backend osg::Geometry implementation to use. NO_PREFERENCE | VERTEX_BUFFER_OBJECT | VERTEX_ARRAY_OBJECT</dd> 
<dt>OSG_WINDOW x y width height</dt> 
<dd>Set the default window dimensions that windows should open up on.</dd> 
<dt>OSG_WRITE_OUT_DEFAULT_VALUES</dt> 
<dd>ON | OFF</dd>
</dl> <h3>options:</h3>
<p><b>-O</b> option - ReaderWriter option</p>
<dl> 
<dt><b>--compressed</b> - Enable the usage of compressed textures,</dt> 
<dd>defaults to OpenGL ARB compressed textures.</dd>
</dl>
<p><b>--compressed-arb</b> - Enable the usage of OpenGL ARB compressed textures</p>
<p><b>--compressed-dxt1</b> - Enable the usage of S3TC DXT1 compressed textures</p>
<p><b>--compressed-dxt3</b> - Enable the usage of S3TC DXT3 compressed textures</p>
<p><b>--compressed-dxt5</b> - Enable the usage of S3TC DXT5 compressed textures</p>
<dl> 
<dt><b>--fix-transparency</b> - fix statesets which are currently</dt> 
<dd>declared as transparent, but should be opaque. Defaults to using the fixTranspancyMode MAKE_OPAQUE_TEXTURE_STATESET_OPAQUE.</dd> 
<dt><b>--fix-transparency-mode</b> &lt;mode_string&gt; - fix statesets which are currently</dt> 
<dd>declared as transparent but should be opaque. The mode_string determines which algorithm is used to fix the transparency, options are:</dd> 
<dt>MAKE_OPAQUE_TEXTURE_STATESET_OPAQUE,</dt> 
<dd>MAKE_ALL_STATESET_OPAQUE.</dd> 
<dt><b>-l</b> libraryName - load plugin of name libraryName</dt> 
<dd>i.e. <b>-l</b> osgdb_pfb Useful for loading reader/writers which can load other file formats in addition to its extension.</dd> 
<dt><b>-e</b> extensionName - load reader/wrter plugin for file extension</dt> 
<dd>i.e. <b>-e</b> pfb Useful short hand for specifying full library name as done with <b>-l</b> above, as it automatically expands to the full library name appropriate for each platform.</dd> 
<dt><b>-o</b> orientation - Convert geometry from input files to output files.</dt> 
<dd>Format of orientation argument must be the following:</dd> 
<dt>X1,Y1,Z1-X2,Y2,Z2</dt> 
<dd>or</dd>
<dd>degrees-A0,A1,A2</dd></dl>
<dl> 
<dt>where X1,Y1,Z1 represent the UP vector in the input</dt> 
<dd>files and X2,Y2,Z2 represent the UP vector of the output file, or degrees is the rotation angle in degrees around axis (A0,A1,A2). For example, to convert a model built in a Y-Up coordinate system to a model with a Z-up coordinate system, the argument may look like</dd> 
<dt>0,1,0-0,0,1</dt> 
<dd>or</dd>
<dd><b>-90-1</b>,0,0</dd></dl>
<dl> 
<dt><b>-t</b> translation - Convert spatial position of output files.</dt> 
<dd>Format of translation argument must be the following :</dd>
<dd>X,Y,Z</dd></dl>
<dl> 
<dt>where X, Y, and Z represent the coordinates of the</dt> 
<dd>absolute position in world space</dd> 
<dt><b>--use-world-frame</b> - Perform transformations in the world frame, rather</dt> 
<dd>than relative to the center of the bounding sphere.</dd> 
<dt><b>--simplify</b> n - Run simplifier prior to output. Argument must be a</dt> 
<dd>normalized value for the resultant percentage reduction. Example: <b>--simplify</b> .5</dd>
<dd>will produce a 50% reduced model.</dd></dl>
<dl> 
<dt><b>-s</b> scale - Scale size of model.</dt> 
<dd>Scale argument must be the following :</dd>
<dd>SX,SY,SZ</dd></dl>
<dl> 
<dt>where SX, SY, and SZ represent the scale factors</dt> 
<dd>Caution: Scaling is done in destination orientation</dd> 
<dt><b>--smooth</b> - Smooth the surface by regenerating surface normals on</dt> 
<dd>all geometry nodes</dd> 
<dt><b>--addMissingColors</b> - Add a white color value to all geometry nodes</dt> 
<dd>that don't have their own color values (<b>--addMissingColours</b> also accepted).</dd>
</dl>
<p><b>--overallNormal</b> - Replace normals with a single overall normal.</p>
<p><b>--enable-object-cache</b> - Enable caching of objects, images, etc.</p>
<p><b>--formats</b> - List all supported formats and their supported options.</p>
<dl> 
<dt><b>--format</b> &lt;format&gt; - Display information about the specified &lt;format&gt;,</dt> 
<dd>where &lt;format&gt; is the file extension, such as &quot;flt&quot;.</dd>
</dl>
<p><b>--plugins</b> - List all supported plugin files.</p>
<dl> 
<dt><b>--plugin</b> &lt;plugin&gt; - Display information about the specified &lt;plugin&gt;,</dt> 
<dd>where &lt;plugin&gt; is the plugin's full path and file name.</dd>
</dl>
