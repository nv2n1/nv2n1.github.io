---
title: "i.ortho.photo(1)"
name: "i-ortho-photo"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-photo/"
description: "i.ortho.photo – Menu driver for the photo imagery programs."
---

<p><i></i><b>i.ortho.photo</b> - Menu driver for the photo imagery programs.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify, geometry</p> <h2>SYNOPSIS</h2>
<p>i.ortho.photo i.ortho.photo --help i.ortho.photo group=name productname=string [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of imagery group for ortho-rectification</dd> 
<dt><b>productname</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Name of Modules <br/> Options: <i>i.group, i.ortho.target, i.ortho.elev, i.ortho.camera, g.gui.photo2image, i.ortho.init, g.gui.image2target, i.ortho.rectify</i> <br/> <b>i.group</b>: 1 - Select/Modify imagery group <br/> <b>i.ortho.target</b>: 2 - Select/Modify imagery group target <br/> <b>i.ortho.elev</b>: 3 - Select/Modify target elevation model <br/> <b>i.ortho.camera</b>: 4 - Select/Modify imagery group camera <br/> <b>g.gui.photo2image</b>: 5 - Compute image-to-photo transformation <br/> <b>i.ortho.init</b>: 6 - Initialize exposure station parameters <br/> <b>g.gui.image2target</b>: 7 - Compute ortho-rectification parameters <br/> <b>i.ortho.rectify</b>: 8 - Ortho-rectify imagery files</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ortho.photo</i> is a menu to launch the different parts of the ortho rectification process of aerial imagery. <i>i.ortho.photo</i> allows the user to ortho-rectify imagery group files consisting of several scanned aerial photographs (raster maps) of a common area. <i>i.ortho.photo</i> guides the user through 8 steps required to ortho-rectify the raster maps in a single imagery group. Alternatively, all the steps can be performed separately by running the appropriate modules.</p> <ul> <li><i>Initialization Options</i></li> <li>Create/Modify imagery group to be orthorectified: i.group</li> <li>Select/Modify target project (formerly known as location) and mapset for orthorectification: i.ortho.target</li> <li>Select/Modify target elevation model used for orthorectification: i.ortho.elev</li> <li>Create/Modify camera file of imagery group: i.ortho.camera</li> <li><i>Transformation Parameters Computation</i></li> <li>Compute image-to-photo transformation: g.gui.photo2image</li> <li>Initialize parameters of camera: i.ortho.init</li> <li>Compute ortho-rectification parameters from ground control points: g.gui.image2target</li> <li><i>Ortho-rectification</i></li> <li>Ortho-rectify imagery group: i.ortho.rectify</li>
</ul> <p>The ortho-rectification procedure in GRASS places the image pixels on the surface of the earth by matching the coordinate system of the aerial image in pixels (<i>image coordinate system</i>) and the coordinate system of the camera sensor in millimetres (<i>photo coordinate system</i>) for the interior orientation of the image, and further to the georeferenced coordinate system defined by projection parameters (<i>target coordinate system</i>) for exterior orientation.</p> <h2>EXAMPLE</h2>
<p>Five groups of input parameters are required for ortho-rectification:</p> <ul> <li>Aerial image (images),</li> <li>Exposure and characteristics of the camera, i.e. its coordinates in target coordinate system and height above sea level, focal length, yaw, pitch and roll, dimensions of the camera sensor and resolution of aerial images,</li> <li>Reference surface, i.e. digital elevation model in the target coordinate system used to normalize the terrain undulation,</li> <li>Topographic reference map used to find corresponding ground control points and/or,</li> <li>Coordinates of ground control points in the target coordinate system.</li>
</ul><p><br/>
<i>Example of an input oblique image in a source project</i></p><p>To ortho-rectify aerial images the user has to follow the menu options step by step. Alternatively, all the steps can be performed separately by running the corresponding modules.</p>
<p>The aerial photos shall be stored in a <b>source project</b> - a general Cartesian coordinate system (XY). Digital elevation model and a map reference (topo sheet or other map used for ground control point matching) shall be stored in a <b>target project</b> in a real-world coordinate system (e.g. ETRS33).</p>
<p>The steps to follow are described below:</p>
<dl> 
<dt><b>1</b></dt> 
<dd><i>Create/Modify imagery group to be orthorectified:</i> <i>i.group</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>In this first step an imagery group of aerial images for ortho-rectification is created or modified. The current imagery group is displayed at the top of the menu. You may select a new or existing imagery group for the ortho-rectification. After choosing this option you will be prompted for the name of a new or existing imagery group. As a result, a new file <i>mapset/group/name_of_group/</i><b>REF</b> is created that contains the names of all images in a group. <br/>
</p>
<pre>IMG_0020 source_mapset
IMG_0021 source_mapset
IMG_0022 source_mapset
</pre>
<dl> 
<dt><b>2</b></dt> 
<dd><i>Select/Modify target project and mapset for orthorectification:</i> <i>i.ortho.target</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>The target project and mapset may be selected or modified in Step 2. You will be prompted for the names of the projected target project and mapset where the ortho-rectified raster maps will reside. The target project is also the project from which the elevation model (raster map) will be selected (see Step 3). In Step 2, a new file <i>mapset/group/name_of_group/</i><b>TARGET</b> is created containing the names of target project and mapset. <br/>
</p>
<pre>ETRS_33N
target_mapset
</pre>
<dl> 
<dt><b>3</b></dt> 
<dd><i>Select/Modify target elevation model used for orthorectification:</i> <i>i.ortho.elev</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>Step 3 allows you to select the raster map from the target project to be used as the elevation model. The elevation model is required for both the computation of photo-to-target parameters (Step 6) and for the ortho-rectification of the imagery group files (Step 8). The raster map selected for the elevation model should cover the entire area of the image group to be ortho-rectified. DTED and DEM files are suitable for use as elevation model in the ortho-rectification program. In Step 3 you will be prompted for the name of the raster map in the target project that you want to use as the elevation model. As a result of this step, a new file <i>mapset/group/name_of_group/</i><b>ELEVATION</b> is created containing the name and mapset of the chosen DEM. <br/>
</p>
<pre>elevation layer :ELEVATION
mapset elevation:target_mapset
location        :ETRS_33N
math expression :(null)
units           :(null)
no data values  :(null)
</pre>
<dl> 
<dt><b>4</b></dt> 
<dd><i> Create/Modify camera file of imagery group:</i> <i>i.ortho.camera</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>In Step 4 you may select or create a camera reference file that will be used with the current imagery group. A camera reference file contains information on the internal characteristics of the aerial camera, as well as the geometry of the fiducial or reseau marks. The most important characteristic of the camera is its focal length. Fiducial or reseau marks locations are required to compute the scanned image to photo coordinate transformation parameter (Step 5). Two new files are created in this step: a file <i>mapset/group/name_of_group/</i><b>CAMERA</b>, containing the name of the reference camera and a file <i>mapset/camera/</i><b>name_of_reference</b>, containing the camera parameters. <br/>
</p>
<pre>CAMERA NAME   sony
CAMERA ID     123
CAMERA XP     0
CAMERA YP     0
CAMERA CFL    16
NUM FID       4
      0 -11.6 0
      1 0 7.7
      2 11.6 0
      3 0 -7.7
</pre>
<dl> 
<dt><b>5</b></dt> 
<dd><i> Compute image-to-photo transformation:</i> <i>g.gui.photo2image</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>The scanned image to photo coordinate transformation parameters, i.e. the &quot;interior orientation&quot;, is computed in Step 5. In this interactive step you associate the scanned reference points (fiducials, reseau marks, etc.) with their known photo coordinates from the camera reference file. A new file <i>mapset/group/name_of_group/</i><b>REF_POINTS</b> is created, containing a list of pairs of coordinates in image and photo coordinate systems. <br/>
</p>
<pre># Ground Control Points File
#
# target location: XY
# target mapset: source_mapset
# source  target  status
# east north east north (1=ok, 0=ignore)
#-------------------------------------------------------------
0 1816     -11.6 0.0     1
2728 3632     0.0 7.7     1
5456 1816     11.6 0.0     1
2728 0.0     0.0 -7.7     1
</pre><p><br/>
<i>Step 5: Image-to-photo transformation of an oblique image</i></p><dl> 
<dt><b>6</b></dt> 
<dd><i> Initialize parameters of camera:</i> <i>i.ortho.init</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>In Step 6, initial camera exposure station parameters and initial variances may be selected or modified.</p> <ul> <li><b>X</b>: East aircraft position;</li> <li><b>Y</b>: North aircraft position;</li> <li><b>Z</b>: Flight height above surface;</li> <li><b>Omega (pitch)</b>: Raising or lowering of the aircraft’s front (turning around the wings’ axis);</li> <li><b>Phi (roll)</b>: Raising or lowering of the wings (turning around the aircraft’s axis);</li> <li><b>Kappa (yaw)</b>: Rotation needed to align the aerial photo to true north: needs to be denoted as +90° for clockwise turn and -90° for a counter-clockwise turn.</li>
</ul><p><br/>
<i>Principle of pitch and yaw</i></p><p>In Step 6, a new file <i>mapset/group/name_of_group/</i><b>INIT_EXP</b> is created, containing camera parameters. <br/>
</p>
<pre>INITIAL XC    215258.345387
INITIAL YC    6911444.022270
INITIAL ZC    1101.991120
INITIAL OMEGA 0.000000
INITIAL PHI   -0.168721
INITIAL KAPPA 3.403392
VARIANCE XC    5.000000
VARIANCE YC    5.000000
VARIANCE ZC    5.000000
VARIANCE OMEGA 0.000000
VARIANCE PHI   0.020153
VARIANCE KAPPA 0.017453
STATUS (1=OK, 0=NOT OK) 0
</pre>
<dl> 
<dt><b>7</b></dt> 
<dd><i> Compute ortho-rectification parameters from ground control points:</i> <i>g.gui.image2target</i></dd>
</dl>
<p>This step is to be run in the <b>target project</b>.</p>
<p>The photo to target transformation parameters, i.e. the &quot;exterior orientation&quot;, is computed in Step 7. In this interactive step, control points are marked on one or more imagery group files and associated with the known standard (e.g. UTM) and elevation coordinates. Reasonable rectification results can be obtained with around twelve control points well distributed over the image. In this step, a new file <i>mapset/group/name_of_group/</i><b>CONTROL_POINTS</b> is created, containing a list of pairs of coordinates of ground control points in photo and target coordinate systems. <br/>
</p>
<pre># Ground Control Points File
#
# target location: ETRS_33N
# target mapset: target_mapset
#	source                          target                     status
#	east	north	height          east	north	height    (1=ok, 0=ignore)
#------------------------------     ----------------------    ---------------
98.3679932698 906.327649515 0.0 	1.0 5.0  100.0             1
733.293023813 1329.61100321 0.0 	2.0 6.0  100.0             1
1292.6317412  1703.76325335 0.0 	3.0 7.0  100.0             1
1625.54617472 1368.11694482 0.0 	4.0 6.0  100.3             1
3239.82849913 1390.97403968 0.0 	7.4 6.0  100.3             1
1570.09788497 2790.06537829 0.0 	3.0 11.0 100.0             1
</pre><p><br/>
<i>Step 7: Detail of ground control points matching in an oblique image and terrain model</i></p><dl> 
<dt><b>8</b></dt> 
<dd><i> Ortho-rectify imagery group:</i> <i>i.ortho.rectify</i></dd>
</dl>
<p>This step is to be run in the <b>source project</b>.</p>
<p>Step 8 is used to perform the actual image ortho-rectification after all of the transformation parameters have been computed. Ortho-rectified raster files will be created in the target project for each selected imagery group file. You may select either the current window in the target project or the minimal bounding window for the ortho-rectified image. <br/> <i>Step 8: Ortho-rectified oblique image</i> As a result, the ortho-rectified raster map is available for visualization and further image analysis.</p> <h2>REFERENCES</h2>
<p>Wolf P.R. (1983). <i>Elements of Photogrammetry: With Air Photo</i> <i>Interpretation and Remote Sensing</i> <b>McGraw Hill Higher Education</b> ISBN-10: 0070713456, ISBN-13: 978-0070713451</p> <h2>SEE ALSO</h2>
<p><i></i> <i>g.gui.image2target,</i> <i>g.gui.photo2image,</i> <i>i.group,</i> <i>i.ortho.camera,</i> <i>i.ortho.elev,</i> <i>i.ortho.init,</i> <i>i.ortho.rectify,</i> <i>i.ortho.target</i> <i></i></p> <h2>AUTHORS</h2>
<p>Mike Baba, DBA Systems, Inc. <br/> GRASS development team, 199?-2017</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.photo source code (history)</p>
<p>Latest change: Friday Aug 08 09:39:19 2025 in commit: ed72c71d8580e872cd6fd345c84a15c324764465</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
