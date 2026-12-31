---

title: "celeste_standalone(1)"
name: "celeste_standalone"
section: "1"
letter: "c"
url: "/docs/linux/man/1-celeste_standalone/"
description: "celeste_standalone – Cloud identification"
---

<p>celeste_standalone – Cloud identification</p> <h2>SYNOPSIS</h2>
<pre><code>celeste_standalone [options] image1 image2 [..]</code></pre><h2>DESCRIPTION</h2>
<p>Celeste has been trained using Support vector machine techniques to identify clouds in photos and remove control points from these areas. celeste_standalone is a command-line tool with all the same functionality as Celeste in hugin.</p>
<p>Simple usage is to just 'clean' an existing project file:</p>

<pre> celeste_standalone -i project.pto -o project.pto
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> &lt;filename&gt;</dt> 
<dd>Input Hugin PTO file. Control points over SVM threshold will be removed before being written to the output file. If -m is set to 1, images in the file will be also be masked.</dd> 
<dt><b>-o</b> &lt;filename&gt;</dt> 
<dd>Output Hugin PTO file. Default: '&lt;filename&gt;_celeste.pto'</dd> 
<dt><b>-d</b> &lt;filename&gt;</dt> 
<dd>SVM model file. Default: 'data/celeste.model'</dd> 
<dt><b>-s</b> &lt;int&gt;</dt> 
<dd>Maximum dimension for re-sized image prior to processing. A higher value will increase the resolution of the mask but is significantly slower. Default: 800</dd> 
<dt><b>-t</b> &lt;float&gt;</dt> 
<dd>SVM threshold. Raise this value to remove fewer control points, lower it to remove more. Range 0 to 1. Default: 0.5</dd> 
<dt><b>-m</b> &lt;1|0&gt;</dt> 
<dd>Create masks when processing Hugin PTO file. Default: 0</dd> 
<dt><b>-f</b> &lt;string&gt;</dt> 
<dd>Mask file format. Options are PNG, JPEG, BMP, GIF and TIFF. Default: PNG</dd> 
<dt><b>-r</b> &lt;1|0&gt;</dt> 
<dd>Filter radius. 0 = large (more accurate), 1 = small (higher resolution mask, slower, less accurate). Default: 0</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage.</dd>
</dl> <h2>AUTHORS</h2>
<p>Written by Tim Nugent.</p>
