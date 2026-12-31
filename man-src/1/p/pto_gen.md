---

title: "pto_gen(1)"
name: "pto_gen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pto_gen/"
description: "pto_gen – Generate a Hugin project file from a list of images."
---

<p>pto_gen – Generate a Hugin project file from a list of images.</p> <h2>SYNOPSIS</h2>
<pre><code>pto_gen [options] image [...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pto_gen</b> assembles a Hugin .pto project file that is suitable as input for further tools such as the <b>cpfind</b> control-point generator, or for opening with the Hugin panorama GUI itself. Functionality is similar to <b>match-n-shift</b>.</p> <h2>USAGE</h2>
<pre>   pto_gen *.jpg
</pre>
<p>This creates a project file from all jpg images, in the same folder as the first photo. The project file is named first_file-last_file.pto using the same convention as the Hugin GUI.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o|--output</b> <i>file</i></dt> 
<dd>Output Hugin PTO file.</dd> 
<dt><b>-p|--projection</b> <i>num</i></dt> 
<dd>Projection type (default: 0)</dd> 
<dt><b>-f|--fov</b> <i>float</i></dt> 
<dd>Horizontal field of view of images (default: 50)</dd> 
<dt><b>-c|--crop=left,right,top,bottom</b></dt> 
<dd>Sets the crop of input images (especially for fisheye lenses)</dd> 
<dt><b>-s|--stacklength</b> <i>num</i></dt> 
<dd>Number of images in stack (default: automatic detection)</dd> 
<dt><b>-l|--linkstacks</b></dt> 
<dd>Link image positions in stacks</dd> 
<dt><b>--distortion</b></dt> 
<dd>Try to load distortion information from lens database</dd> 
<dt><b>--vignetting</b></dt> 
<dd>Try to load vignetting information from lens database</dd> 
<dt><b>-h|--help</b></dt> 
<dd>shows help</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
