---
title: "tk_imagechanged(3)"
name: "tk_imagechanged"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_imagechanged/"
description: "Tk_ImageChanged – notify widgets that image needs to be redrawn"
---

<p>Tk_ImageChanged – notify widgets that image needs to be redrawn</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_ImageChanged(model, x, y, width, height, imageWidth, imageHeight)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tk_ImageMaster <i>model</i> (in)</dt> 
<dd>Token for image, which was passed to image's <i>createProc</i> when the image was created.</dd> 
<dt>int <i>x</i> (in)</dt> 
<dd>X-coordinate of upper-left corner of region that needs redisplay (measured from upper-left corner of image).</dd> 
<dt>int <i>y</i> (in)</dt> 
<dd>Y-coordinate of upper-left corner of region that needs redisplay (measured from upper-left corner of image).</dd> 
<dt>int <i>width</i> (in)</dt> 
<dd>Width of region that needs to be redrawn, in pixels.</dd> 
<dt>int <i>height</i> (in)</dt> 
<dd>Height of region that needs to be redrawn, in pixels.</dd> 
<dt>int <i>imageWidth</i> (in)</dt> 
<dd>Current width of image, in pixels.</dd> 
<dt>int <i>imageHeight</i> (in)</dt> 
<dd>Current height of image, in pixels.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>An image manager calls <b>Tk_ImageChanged</b> for an image whenever anything happens that requires the image to be redrawn. As a result of calling <b>Tk_ImageChanged</b>, any widgets using the image are notified so that they can redisplay themselves appropriately. The <i>model</i> argument identifies the image, and <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i> specify a rectangular region within the image that needs to be redrawn. <i>imageWidth</i> and <i>imageHeight</i> specify the image's (new) size.</p>
<p><i>Tk_ImageModel</i> is synonym for <i>Tk_ImageMaster</i></p>
<p>An image manager should call <b>Tk_ImageChanged</b> during its <i>createProc</i> to specify the image's initial size and to force redisplay if there are existing instances for the image. If any of the pixel values in the image should change later on, <b>Tk_ImageChanged</b> should be called again with <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i> values that cover all the pixels that changed. If the size of the image should change, then <b>Tk_ImageChanged</b> must be called to indicate the new size, even if no pixels need to be redisplayed.</p> <h2>SEE ALSO</h2>
<p>Tk_CreateImageType</p> <h2>KEYWORDS</h2>
<p>images, redisplay, image size changes</p>
