---

title: "align_image_stack(1)"
name: "align_image_stack"
section: "1"
letter: "a"
url: "/docs/linux/man/1-align_image_stack/"
description: "align_image_stack – Align overlapping images for HDR or focus stack creation"
---

<p>align_image_stack – Align overlapping images for HDR or focus stack creation</p> <h2>SYNOPSIS</h2>
<pre><code>align_image_stack [options] input files</code></pre><h2>DESCRIPTION</h2>
<p>align_image_stack is used for the alignment of slightly misaligned images or for the registration of a stereo images pair. When several differently exposed images are taken in the process of creating a High Dynamic Range image, the images are not perfectly aligned, and the quality of the HDR image created will suffer from this. align_image_stack uses the tools available to hugin to optimize the roll, pitch and yaw, as well as some parameters of the lens geometry, to align the images.</p> <h2>OPTIONS</h2>
<p>Modes of operation:</p>
<dl> 
<dt><b>-p</b> <i>file</i></dt> 
<dd>Output .pto file (useful for debugging, or further refinement)</dd> 
<dt><b>-a</b> <i>prefix</i></dt> 
<dd>Output aligned images as prefix_xxxx.tif</dd> 
<dt><b>-o</b> <i>output</i></dt> 
<dd>Align images and merge them to HDR, generate output.hdr</dd>
</dl>
<p>Modifiers:</p>
<dl> 
<dt><b>-v</b></dt> 
<dd>Verbose, print progress messages. Repeat for higher verbosity</dd> 
<dt><b>-e</b></dt> 
<dd>Assume input images are full frame fish eye (default: rectilinear)</dd> 
<dt><b>-t</b> <i>num</i></dt> 
<dd>Remove all control points with an error higher than num pixels (default: 3)</dd> 
<dt><b>--corr=num</b></dt> 
<dd>Correlation threshold for identifying control points (default: 0.9)</dd> 
<dt><b>-f</b> <i>HFOV</i></dt> 
<dd>Approximate horizontal field of view of input images, use if EXIF info not complete</dd> 
<dt><b>-m</b></dt> 
<dd>Optimize field of view for all images, except for first. Useful for aligning focus stacks with slightly different magnification.</dd> 
<dt><b>-d</b></dt> 
<dd>Optimize radial distortion for all images, except for first.</dd> 
<dt><b>-i</b></dt> 
<dd>Optimize image center shift for all images, except for first.</dd> 
<dt><b>-x</b></dt> 
<dd>Optimize X coordinate of camera position</dd> 
<dt><b>-y</b></dt> 
<dd>Optimize Y coordinate of camera position</dd> 
<dt><b>-z</b></dt> 
<dd>Optimize Z coordinate of camera position</dd> 
<dt><b>-S</b></dt> 
<dd>Assume stereo images - allow horizontal shift of control points.</dd> 
<dt><b>-A</b></dt> 
<dd>Align stereo window - assumes -S</dd> 
<dt><b>-P</b></dt> 
<dd>Align stereo window with pop-out effect - assumes -S</dd> 
<dt><b>-C</b></dt> 
<dd>Auto crop the image to the area covered by all images</dd> 
<dt><b>-c</b> <i>num</i></dt> 
<dd>Number of control points (per grid) to create between adjacent images (default: 8)</dd> 
<dt><b>-l</b></dt> 
<dd>Assume linear input files</dd> 
<dt><b>-s</b> <i>scale</i></dt> 
<dd>Scale down image by 2^scale (default: 1 [2x down-sampling])</dd> 
<dt><b>-g</b> <i>gsize</i></dt> 
<dd>Break image into a rectangular grid (gsize x gsize) and attempt to find num control points in each section (default: 5 [5x5 grid])</dd> 
<dt><b>--distortion</b></dt> 
<dd>Try to load distortion information from lens database</dd> 
<dt><b>--use-given-order</b></dt> 
<dd>Use the image order as given on the command line. (By default images will be sorted by exposure values.)</dd> 
<dt><b>--gpu</b></dt> 
<dd>Use GPU for remapping</dd> 
<dt><b>-h</b></dt> 
<dd>Display help summary.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Pablo d'Angelo. Also contains contributions from Douglas Wilkins, Ippei Ukai, Ed Halley, Bruno Postle, Gerry Patterson and Brent Townshend. Stereo functionality added by Vladimir Nadvornik.</p>
<p>This man page was written by Cyril Brulebois &lt;cyril.brulebois@enst-bretagne.fr&gt;, updated by Terry Duell, and is licensed under the same terms as the hugin package itself.</p>
