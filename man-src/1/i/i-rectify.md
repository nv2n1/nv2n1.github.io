---
title: "i.rectify(1)"
name: "i-rectify"
section: "1"
letter: "i"
url: "/docs/linux/man/1-i-rectify/"
description: "i.rectify – Rectifies an image by computing a coordinate transformation for each pixel in the image based on the control points."
---

<p><i></i><b>i.rectify</b> - Rectifies an image by computing a coordinate transformation for each pixel in the image based on the control points.</p> <h2>KEYWORDS</h2>
<p>imagery, rectify, geometry</p> <h2>SYNOPSIS</h2>
<p>i.rectify i.rectify --help i.rectify [-cat] group=name [input=name[,name,...]] extension=string order=integer [resolution=float] [memory=memory in MB] [method=string] [--help] [--verbose] [--quiet] [--ui]</p><h3>Flags:</h3><dl> 
<dt><b>-c</b></dt> 
<dd>Use current region settings in target location (def.=calculate smallest area)</dd> 
<dt><b>-a</b></dt> 
<dd>Rectify all raster maps in group</dd> 
<dt><b>-t</b></dt> 
<dd>Use thin plate spline</dd> 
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
<dt><b>order</b>=<i>integer</i> <b>[required]</b></dt> 
<dd>Rectification polynomial order (1-3) <br/> Options: <i>1-3</i> <br/> Default: <i>1</i></dd> 
<dt><b>resolution</b>=<i>float</i></dt> 
<dd>Target resolution (ignored if -c flag used)</dd> 
<dt><b>memory</b>=<i>memory in MB</i></dt> 
<dd>Maximum memory to be used (in MB) <br/> Cache size for raster rows <br/> Default: <i>300</i></dd> 
<dt><b>method</b>=<i>string</i></dt> 
<dd>Interpolation method to use <br/> Options: <i>nearest, linear, cubic, lanczos, linear_f, cubic_f, lanczos_f</i> <br/> Default: <i>nearest</i></dd>
</dl><h2>DESCRIPTION</h2>
<p><i>i.rectify</i> uses the control points included in the source data or identified with the Ground Control Points Manager to calculate a transformation matrix and then converts x,y cell coordinates to standard map coordinates for each pixel in the image. The result is a planimetric image with a transformed coordinate system (i.e., a different coordinate system than before it was rectified). Supported transformation methods are first, second, and third order polynomial and thin plate spline. Thin plate spline is recommended for ungeoreferenced satellite imagery where ground control points (GCPs) are included. Examples are NOAA/AVHRR and ENVISAT imagery which include throusands of GCPs.</p>
<p>If no ground control points are available, the Ground Control Points Manager must be run before <i>i.rectify</i>. An image must be georeferenced before it can reside in a standard coordinate project, and therefore be analyzed with the other map layers there. Upon completion of <i>i.rectify</i>, the rectified image is deposited in the target standard coordinate project. This project is selected using <i>i.target</i>.</p>
<p>More than one raster map may be rectified at a time. Each cell file should be given a unique output file name. The rectified image or rectified raster maps will be located in the target project when the program is completed. The original unrectified files are not modified or removed.</p>
<p>If the <b>-c</b> flag is used, <i>i.rectify</i> will only rectify that portion of the image or raster map that occurs within the chosen window region in the target project, and only that portion of the cell file will be relocated in the target database. It is important therefore, to check the current mapset window in the target project if the <b>-c</b> flag is used.</p>
<p>If you are rectifying a file with plans to patch it to another file using the GRASS program <i>r.patch</i>, choose option number one, the current window in the target project. This window, however, must be the default window for the target project. When a file being rectified is smaller than the default window in which it is being rectified, NULLs are added to the rectified file. Patching files of the same size that contain NULL data, eliminates the possibility of a no-data line in the patched result. This is because, when the images are patched, the NULLs in the image are &quot;covered&quot; with non-NULL pixel values. When rectifying files that are going to be patched, rectify all of the files using the same default window.</p> <h3>Coordinate transformation</h3>
<p>The desired order of transformation (1, 2, or 3) is selected with the <b>order</b> option. The program will calculate the RMSE and check the required number of points.</p> <h3>Linear affine transformation (1st order transformation)</h3>
<p>x’ = ax + by + c <br/> y’ = Ax + By + C The a, b, c, A, B, C are determined by least squares regression based on the control points entered. This transformation applies scaling, translation and rotation. It is NOT a general purpose rubber-sheeting like TPS, nor is it ortho-photo rectification using a DEM, not second order polynomial, etc. It can be used if (1) you have geometrically correct images, and (2) the terrain or camera distortion effect can be ignored.</p> <h3>Polynomial Transformation Matrix (2nd, 3d order transformation)</h3>
<p><i>i.rectify</i> uses a first, second, or third order transformation matrix to calculate the registration coefficients. The number of control points required for a selected order of transformation (represented by n) is <br/> ((n + 1) * (n + 2) / 2) or 3, 6, and 10 respectively. It is strongly recommended that one or more additional points be identified to allow for an overly-determined transformation calculation which will generate the Root Mean Square (RMS) error values for each included point. The RMS error values for all the included control points are immediately recalculated when the user selects a different transformation order from the menu bar. The polynomial equations are performed using a modified Gaussian elimination method.</p> <h3>Thin plate spline (TPS) transformation</h3>
<p>TPS transformation is selected with the <b>-t</b> flag. This method of coordinate transformation is recommended for satellite imagery where hundreds or thousands of GCPs are included, and for historical printed or scanned maps with unknown georeferencing and/or known localized distortions.</p>
<p>TPS combines a linear affine transformation with individual transformation coefficients for each GCP, using the radial basis kernel function with the distance <i>dist</i> between any two points: <br/> dist2 * log(dist) As a consequence, localized distortions can be removed with TPS transformation. For example, scan line sensors will have due to the changing viewing angle larger distortions towards the end points of the scan line than at the center of the scan line. Even higher order polynomial transformations are not able to remove these locally different distortions, but TPS transformation can. For best results, TPS requires an even and, for localized distortions, dense spacing of GCPs.</p> <h3>Resampling method</h3>
<p>The rectified data is resampled with one of seven different methods: <i>nearest</i>, <i>bilinear</i>, <i>cubic</i>, <i>lanczos</i>, <i>bilinear_f</i>, <i>cubic_f</i>, or <i>lanczos_f</i>.</p>
<p>The <i>method=nearest</i> method, which performs a nearest neighbor assignment, is the fastest of the resampling methods. It is primarily used for categorical data such as a land use classification, since it will not change the values of the data cells. The <i>method=bilinear</i> method determines the new value of the cell based on a weighted distance average of the 4 surrounding cells in the input map. The <i>method=cubic</i> method determines the new value of the cell based on a weighted distance average of the 16 surrounding cells in the input map. The <i>method=lanczos</i> method determines the new value of the cell based on a weighted distance average of the 25 surrounding cells in the input map.</p>
<p>The bilinear, cubic and lanczos interpolation methods are most appropriate for continuous data and cause some smoothing. These options should not be used with categorical data, since the cell values will be altered.</p>
<p>In the bilinear, cubic and lanczos methods, if any of the surrounding cells used to interpolate the new cell value are NULL, the resulting cell will be NULL, even if the nearest cell is not NULL. This will cause some thinning along NULL borders, such as the coasts of land areas in a DEM. The <i>bilinear_f</i>, <i>cubic_f</i> and <i>lanczos_f</i> interpolation methods can be used if thinning along NULL edges is not desired. These methods &quot;fall back&quot; to simpler interpolation methods along NULL borders. That is, from lanczos to cubic to bilinear to nearest.</p>
<p>If nearest neighbor assignment is used, the output map has the same raster format as the input map. If any of the other interpolations is used, the output map is written as floating point.</p> <h2>NOTES</h2>
<p>If <i>i.rectify</i> starts normally but after some time the following text is seen: <br/> ERROR: Error writing segment file <br/> the user may try the <b>-c</b> flag or the module needs more free space on the hard drive.</p> <h2>SEE ALSO</h2>
<p>The GRASS 4 <i></i> <i>Image</i> <i>Processing manual</i></p>
<p><i></i> <i>m.transform,</i> <i>r.proj,</i> <i>v.proj,</i> <i>i.group,</i> <i>i.target</i> <i></i> <br/> <i></i> <i>Ground Control Points Manager</i> <i></i></p> <h2>AUTHORS</h2>
<p>William R. Enslin, Michigan State University, Center for Remote Sensing</p>
<p>Modified for GRASS 5.0 by: <br/> Luca Palmeri (palmeri@ux1.unipd.it) <br/> Bill Hughes <br/> Pierre de Mouveaux (pmx@audiovu.com) <br/> CMD mode by Bob Covill</p> <h2>SOURCE CODE</h2>
<p>Available at: i.rectify source code (history)</p>
<p>Latest change: Tuesday Nov 11 15:17:03 2025 in commit: 59f1608a354cb5e6c1a7a5cc477633b8632d1774</p>
<p>Main index | Imagery index | Topics index | Keywords index | Graphical index | Full index</p>
<p>© 2003-2026 GRASS Development Team, GRASS 8.5.0 Reference Manual</p>
