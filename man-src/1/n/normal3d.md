---
title: "normal3d(1)"
name: "normal3d"
section: "1"
letter: "n"
url: "/docs/linux/man/1-normal3d/"
description: "normal3d – apply transformation matrix in Raster3D input file"
---

<p>normal3d – apply transformation matrix in Raster3D input file</p>
 <h2>SYNOPSIS</h2>
<pre><code>normal3d [options] &lt; infile.r3d &gt; normalized.r3d</code></pre><h2>DESCRIPTION</h2>
<p><i>normal3d</i> reads a Raster3D input file from stdin, applies any coordinate manipulations specified in the header, and writes the modified file to stdout.</p>
<p>The output file from normal3d describes exactly the same image as the original input file. Header records are left unchanged except for the transfomation matrix (which becomes the identity matrix) and the format specifiers (which are set to *). The -h flag suppresses all header records in the output file. All objects in the input file are also in the output file, but their coordinate descriptions have been normalized (i.e. the original transformation matrix has been applied).</p>
 <h2>OPTIONS</h2>
<p><b>-ang AA</b></p>
<p>Only relevant for generating stereo pairs. By default stereo separation is created using a shear operator. The -ang option instead introduces an angular separation by rotating the left and right eye images by +/- AA degrees with respect to the original view angle.</p>

<p><b>-expand</b></p>
<p>In-line and normalize all instances of file indirection in the input stream. This results in a single input file containing no file indirection. The default is to simply copy file indirection lines (those beginning with @) to the new input file without opening them or normalizing their contents.</p>
<p><b>-h</b></p>
<p>Suppress header records in output. This option is useful for producing files which describe only part of a scene, and which are to be later combined with descriptor files</p>
<p><b>-size HHHxVVV</b></p>
<p>Force the image size to HHH pixels horizontal and VVV pixels vertical.</p>
<p><b>-stereo [scratch]</b></p>
<p>This option causes the program to produce two additional files, left.r3d and right.r3d, that contain header records suitable for rendering the normalized object desctiption file as a side-by-side stereo pair. This option always suppresses header records in the primary output file. If a scratch directory name is given, it is prepended to give output files {scratch}_left.r3d and {scratch}_right.r3d</p>
 <h2>SOURCE</h2>
<p><b>web URL:</b> <br/> http://www.bmsc.washington.edu/raster3d/raster3d.html</p>
<p><b>contact:		</b> <br/> Ethan A Merritt <br/> University of Washington, Seattle WA 98195 <br/> merritt@u.washington.edu</p>
 <h2>SEE ALSO</h2>
<p>render(l), raster3d(l), stereo3d(l)</p> <h2>AUTHORS</h2><p> Ethan A Merritt.</p>
