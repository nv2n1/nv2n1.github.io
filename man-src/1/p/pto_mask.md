---

title: "pto_mask(1)"
name: "pto_mask"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pto_mask/"
description: "pto_mask – Apply a mask"
---

<p>pto_mask – Apply a mask</p> <h2>SYNOPSIS</h2>
<pre><code>pto_mask [options] input.pto</code></pre><h2>DESCRIPTION</h2>
<p><b>pto_mask</b> applies a mask to nominated images</p> <h2>USAGE</h2>
<pre>   pto_mask --mask=maskfile
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> | --output=file.pto</dt> 
<dd>Output Hugin PTO file. Default: &lt;filename&gt;_mask.pto</dd> 
<dt><b>--mask=filename@imgNr</b></dt> 
<dd>Read the mask from the file and assign to given image</dd> 
<dt><b>--rotate=CLOCKWISE|90|COUNTERCLOCKWISE|-90</b></dt> 
<dd>Rotates the mask clock- or counterclockwise</dd> 
<dt><b>--process=CLIP|SCALE|PROP_SCALE</b></dt> 
<dd>Specify how the mask should be modified if the mask is created for an image with different size  <pre>   * CLIP: clipping (Default)
   * SCALE: Scaling width and height individually
   * PROP_SCALE: Proportional scale
    </pre> </dd> 
<dt><b>-h</b> | --help</dt> 
<dd>Shows this help</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Modes</p>
