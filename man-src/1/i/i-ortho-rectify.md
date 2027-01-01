---
title: "i.ortho.rectify(1)"
name: "i-ortho-rectify"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-ortho-rectify/"
description: "i.ortho.rectify – Orthorectifies an image by using the image to photo coordinate transformation matrix."
---

<p><i></i><b>i.ortho.rectify</b> - Orthorectifies an image by using the image to photo coordinate transformation matrix.</p> <h2>KEYWORDS</h2>
<p>imagery, orthorectify</p> <h2>SYNOPSIS</h2>
<p>i.ortho.rectify i.ortho.rectify --help i.ortho.rectify [-cap] group=name [input=name[,name,...]] extension=string [resolution=float] [memory=memory in MB] [method=string] [angle=name] [--overwrite] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Use current region settings in target project (location) (def.=calculate smallest area)</dd> 
<dt><b>-a</b></dt> 
<dd>Rectify all raster maps in group</dd> 
<dt><b>-p</b></dt> 
<dd>Enable panorama camera correction</dd> 
<dt><b>--overwrite</b></dt> 
<dd>Allow output files to overwrite existing files</dd> 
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
<dd>Name of input imagery group</dd> 
<dt><b>input</b>=<i>name[,</i><i>name</i>,...]</dt> 
<dd>Name of input raster map(s)</dd> 
<dt><b>extension</b>=<i>string</i> <b>[required]</b></dt> 
<dd>Output raster map(s) suffix</dd> 
<dt><b>resolution</b>=<i>float</i></dt> 
<dd>Target resolution (ignored if -c flag used)</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Interpolation method to use <br/> Options: <i>nearest, linear, cubic, lanczos, linear_f, cubic_f, lanczos_f</i> <br/> Default: <i>nearest</i></dd> 
<dt><b>angle</b>=<i>name</i></dt> 
<dd>Raster map with camera angle relative to ground surface</dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.ortho.rectify</i> rectifies an image by using the image to photo coordinate transformation matrix created by g.gui.photo2image and the rectification parameters created by g.gui.image2target. Rectification is the process by which the geometry of an image is made planimetric. This is accomplished by mapping an image from one coordinate system to another. In <i>i.ortho.rectify</i> the parameters computed by g.gui.photo2image and g.gui.image2target are used in equations to convert x,y image coordinates to standard map coordinates for each pixel in the image. The result is an image with a standard map coordinate system, compensated for relief distortions and photographic tilt. Upon completion of the program the rectified image is deposited in a previously targeted GRASS project (location).</p>
<p>Images can be resampled with various different interpolation methods: nearest neighbor assignment, bilinear and bicubic interpolation. The bilinear and bicubic interpolation methods are also available with a fallback option. These methods &quot;fall back&quot; to simpler interpolation methods along NULL borders. That is, from bicubic to bilinear to nearest.</p>
<p>The process may take an hour or more depending on the size of the image, the speed of the computer, the number files, and the size and resolution of the selected window.</p>
<p>The rectified image will be located in the target project when the program is completed. The original unrectified files are not modified or removed.</p>
<p>The optional <i>angle</i> output holds the camera angle in degrees to the local surface, considering local slope and aspect. A value of 90 degrees indicates that the camera angle was orthogonal to the local surface, a value of 0 degrees indicates that the camera angle was parallel to the local surface and negative values indicate that the surface was invisible to the camera. As a rule of thumb, values below 30 degrees indicate problem areas where the orthorectified output will appear blurred. Because terrain shadowing effects are not considered, areas with high camera angles may also appear blurred if they are located (viewed from the camera position) behind mountain ridges or peaks.</p>
<p><i>i.ortho.rectify</i> can be run directly, specifying options in the command line or the GUI, or it can be invoked as OPTION 8 through i.ortho.photo. If invoked though i.ortho.photo, an interactive terminal is used to determine the options.</p> <h3>Interactive mode</h3>
<p>You are first asked if all images within the imagery group should be rectified. If this option is not chosen, you are asked to specify for each image within the imagery group whether it should be rectified or not.</p>
<p>More than one file may be rectified at a time. Each file should have a unique output file name. The next prompt asks you for an extension to be appended to the rectified images.</p>
<p>The next prompt will ask you whether a camera angle map should be produced and if yes, what should be its name.</p>
<p>After that you are asked if overwriting existing maps in the target project and mapset should be allowed.</p>
<p>The next prompt asks you to select one of two windows:</p>

<pre>      Please select one of the following options
      1.   Use the current window in the target project
      2.   Determine the smallest window which covers the image
      &gt;
</pre>
<p>If you choose option 2, you can also specify a desired target resolution.</p>
<p><i>i.ortho.rectify</i> will only rectify that portion of the image that occurs within the chosen window. Only that portion will be relocated in the target database. It is therefore important to check the current window in the target project if choice number one is selected.</p>
<p>Next you are asked to select an interpolation method. <br/>
</p>
<pre>      Please select one of the following interpolation methods
      1. nearest neighbor
      2. bilinear
      3. bicubic
      4. bilinear with fallback
      5. bicubic with fallback
      &gt;
</pre>
<p>The last prompt will ask you about the amount of memory to be used by <i>i.ortho.rectify</i>.</p> <h2>SEE ALSO</h2>
<p><i></i> <i>i.ortho.photo,</i> <i>i.ortho.camera,</i> <i>g.gui.photo2image,</i> <i>g.gui.image2target,</i> <i>i.ortho.init,</i> <i>i.rectify</i> <i></i></p> <h2>AUTHORS</h2>
<p>Mike Baba, DBA Systems, Inc. <br/> Updated rectification and elevation map to FP 1/2002 Markus Neteler <br/> Bugfixes and enhancements 12/2010 Markus Metz</p> <h2>SOURCE CODE</h2>
<p>Available at: i.ortho.rectify source code (history)</p>
<p>Latest change: Saturday Oct 25 22:50:58 2025 in commit: ee87f21833475fd40805f58d1702f7d64478a27b</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
