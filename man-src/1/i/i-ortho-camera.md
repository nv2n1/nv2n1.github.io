---
title: "i.ortho.camera(1)"
name: "i-ortho-camera"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-camera/"
description: "i.ortho.camera – Select and modify the imagery group camera reference file."
---

<p><i></i><b>i.ortho.camera</b> - Select and modify the imagery group camera reference file.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify</p> <h2>SYNOPSIS</h2>
<p>i.ortho.camera i.ortho.camera --help i.ortho.camera [group=name] camera=name [name=string] [id=string] [clf=float] [pp=east,north] [fid=east,north[,east,north,...]] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>--help</b></dt> 
<dd>Print usage summary</dd> 
<dt><b>--verbose</b></dt> 
<dd>Verbose module output</dd> 
<dt><b>--quiet</b></dt> 
<dd>Quiet module output</dd> 
<dt><b>--ui</b></dt> 
<dd>Force launching GUI dialog</dd>
</dl><h3>Parameters:</h3><dl> 
<dt><b>group</b>=<i>name</i></dt> 
<dd>Name of imagery group for ortho-rectification</dd> 
<dt><b>camera</b>=<i>name</i> <b>[required]</b></dt> 
<dd>Name of camera reference file <br/> Name of input file</dd> 
<dt><b>name</b>=<i>string</i></dt> 
<dd>Camera name</dd> 
<dt><b>id</b>=<i>string</i></dt> 
<dd>Camera id</dd> 
<dt><b>clf</b>=<i>float</i></dt> 
<dd>Calibrated focal length</dd> 
<dt><b>pp</b>=<i>east,north</i></dt> 
<dd>Principal point coordinates <br/> Coordinates</dd> 
<dt><b>fid</b>=<i>east,north[,</i><i>east,north</i>,...]</dt> 
<dd>Fiducial coordinates <br/> Coordinates</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ortho.camera</i> creates or modifies entries in a camera reference file. For ortho-photo rectification, a camera reference file is required for computation of scanned image to photo-coordinate transformation parameters. There are two coordinate systems: The image coordinate system (in pixels) and the photo coordinate system (in milli-meters). The inner orientation establishes a relation between the pixels and the image coordinates with help of fiducial marks.</p>
<p>The first prompt in the program will ask you for the name of the camera reference file to be created or modified. You may create a new camera reference file by entering a new name, or modify an existing camera reference file by entering the name of an existing camera file.</p>
<p>After entering the camera file name, following menu is displayed:</p>
<p>Please provide the following information</p>

<pre>    CAMERA NAME:               <i>camera name</i>______
    CAMERA IDENTIFICATION:     <i>identification</i>___
    CALIBRATED FOCAL LENGTH mm.:_________________
    POINT OF SYMMETRY (X)   mm.:_________________
    POINT OF SYMMETRY (Y)   mm.:_________________
    MAXIMUM NUMBER OF FIDUCIALS:_________________
   AFTER COMPLETING ALL ANSWERS, HIT &lt;ESC&gt; TO CONTINUE
               (OR &lt;Ctrl-C&gt; TO CANCEL)
</pre><p>The camera name and identification describe the camera reference file. The calibrated focal length and the point of symmetry are used in computing the photo-to-target transformation parameters. These values should be entered from the camera calibration report (usually available from the photograph supplier).</p><p><i>This example is the camera Zeiss LMK9 265-002A belonging to the Hellenic</i> <i>Military Geographical Survey (HMGS) and calibrated in December 1985</i></p>
<p>The photo coordinate system origin is the so-called calibrated principal point (PP, Principal Point of Symmetry) which is in the center of the image. The origin of the axes is at the intersection of the radii traced from the fiducial marks. In the ideal case of no deviations in the camera (see camera calibration certificate) the center is the origin and the values are 0 for both X and Y of Point of Symmetry. But usually the principal point does not fall on the intersection of the radii at the center of the picture. This eccentricity is usually of the order of a few micrometers.</p>
<p>You are then asked to enter the X and Y photo coordinates of each fiducial as follows. These fiducials (or reseau) marks are index marks imaged on film which serve as reference photo coordinate system. The maximum number of fiducials will determine the number of fiducial or reseau coordinate pairs to be entered below. The origin is the center of the image (or the point of symmetry) and X and Y are left-right and up-down. The order is up to the user, but must be kept consistent throughout the rectification process.</p>
<p>On this screen you should enter the fiducial or reseau photo-coordinates as given in the camera calibration report. The X, and Y coordinates are in milli-meters from the principle point.</p>
<p>Please provide the following information <br/>
</p>
<pre>    Fid#    FID ID          X          Y
    1__    _____        0.0___    0.0___
    2__    _____        0.0___    0.0___
    3__    _____        0.0___    0.0___
    4__    _____        0.0___    0.0___
    5__    _____        0.0___    0.0___
    6__    _____        0.0___    0.0___
    7__    _____        0.0___    0.0___
    8__    _____        0.0___    0.0___
    9__    _____        0.0___    0.0___
    10_    _____        0.0___    0.0___
             next:  end__
     AFTER COMPLETING ALL ANSWERS, HIT &lt;ESC&gt; TO CONTINUE
                    (OR &lt;Ctrl-C&gt; TO CANCEL)
</pre><p>The input display is repeated until the number of MAXIMUM FIDUCIALS is reached.</p><h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.photo,</i> <i>g.gui.photo2image,</i> <i>g.gui.image2target,</i> <i>i.ortho.init</i> <i></i></p> <h2>AUTHOR</h2>
<p>Mike Baba, DBA Systems, Inc.</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.camera source code (history)</p>
<p>Latest change: Thursday May 08 14:35:40 2025 in commit: 9528b1e38ba37992c1597a979dc3efbb07b74ec5</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
