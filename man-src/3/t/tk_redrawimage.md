---
title: "tk_redrawimage(3)"
name: "tk_redrawimage"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk_redrawimage/"
description: "Tk_GetImage, Tk_RedrawImage, Tk_SizeOfImage, Tk_FreeImage – use an image in a widget"
---

<p>Tk_GetImage, Tk_RedrawImage, Tk_SizeOfImage, Tk_FreeImage – use an image in a widget</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tk.h&gt;
Tk_Image
Tk_GetImage(interp, tkwin, name, changeProc, clientData)
Tk_RedrawImage(image, imageX, imageY, width, height, drawable, drawableX, drawableY)
Tk_SizeOfImage(image, widthPtr, heightPtr)
Tk_FreeImage(image)</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>Tcl_Interp <i>*interp</i> (in)</dt> 
<dd>Place to leave error message.</dd> 
<dt>Tk_Window <i>tkwin</i> (in)</dt> 
<dd>Window in which image will be used.</dd> 
<dt>const char <i>*name</i> (in)</dt> 
<dd>Name of image.</dd> 
<dt>Tk_ImageChangedProc <i>*changeProc</i> (in)</dt> 
<dd>Procedure for Tk to invoke whenever image content or size changes.</dd> 
<dt>ClientData <i>clientData</i> (in)</dt> 
<dd>One-word value for Tk to pass to <i>changeProc</i>.</dd> 
<dt>Tk_Image <i>image</i> (in)</dt> 
<dd>Token for image instance; must have been returned by a previous call to <b>Tk_GetImage</b>.</dd> 
<dt>int <i>imageX</i> (in)</dt> 
<dd>X-coordinate of upper-left corner of region of image to redisplay (measured in pixels from the image's upper-left corner).</dd> 
<dt>int <i>imageY</i> (in)</dt> 
<dd>Y-coordinate of upper-left corner of region of image to redisplay (measured in pixels from the image's upper-left corner).</dd> 
<dt>int <i>width</i> ((in))</dt> 
<dd>Width of region of image to redisplay.</dd> 
<dt>int <i>height</i> ((in))</dt> 
<dd>Height of region of image to redisplay.</dd> 
<dt>Drawable <i>drawable</i> (in)</dt> 
<dd>Where to display image. Must either be window specified to <b>Tk_GetImage</b> or a pixmap compatible with that window.</dd> 
<dt>int <i>drawableX</i> (in)</dt> 
<dd>Where to display image in <i>drawable</i>: this is the x-coordinate in <i>drawable</i> where x-coordinate <i>imageX</i> of the image should be displayed.</dd> 
<dt>int <i>drawableY</i> (in)</dt> 
<dd>Where to display image in <i>drawable</i>: this is the y-coordinate in <i>drawable</i> where y-coordinate <i>imageY</i> of the image should be displayed.</dd> 
<dt>int <i>widthPtr</i> (out)</dt> 
<dd>Store width of <i>image</i> (in pixels) here.</dd> 
<dt>int <i>heightPtr</i> (out)</dt> 
<dd>Store height of <i>image</i> (in pixels) here.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>These procedures are invoked by widgets that wish to display images. <b>Tk_GetImage</b> is invoked by a widget when it first decides to display an image. <i>name</i> gives the name of the desired image and <i>tkwin</i> identifies the window where the image will be displayed. <b>Tk_GetImage</b> looks up the image in the table of existing images and returns a token for a new instance of the image. If the image does not exist then <b>Tk_GetImage</b> returns NULL and leaves an error message in interpreter <i>interp</i>'s result.</p>
<p>When a widget wishes to actually display an image it must call <b>Tk_RedrawImage</b>, identifying the image (<i>image</i>), a region within the image to redisplay (<i>imageX</i>, <i>imageY</i>, <i>width</i>, and <i>height</i>), and a place to display the image (<i>drawable</i>, <i>drawableX</i>, and <i>drawableY</i>). Tk will then invoke the appropriate image manager, which will display the requested portion of the image before returning.</p>
<p>A widget can find out the dimensions of an image by calling <b>Tk_SizeOfImage</b>: the width and height will be stored in the locations given by <i>widthPtr</i> and <i>heightPtr</i>, respectively.</p>
<p>When a widget is finished with an image (e.g., the widget is being deleted or it is going to use a different image instead of the current one), it must call <b>Tk_FreeImage</b> to release the image instance. The widget should never again use the image token after passing it to <b>Tk_FreeImage</b>. There must be exactly one call to <b>Tk_FreeImage</b> for each call to <b>Tk_GetImage</b>.</p>
<p>If the contents or size of an image changes, then any widgets using the image will need to find out about the changes so that they can redisplay themselves. The <i>changeProc</i> and <i>clientData</i> arguments to <b>Tk_GetImage</b> are used for this purpose. <i>changeProc</i> will be called by Tk whenever a change occurs in the image; it must match the following prototype:</p> <pre>typedef void <b>Tk_ImageChangedProc</b>(
        ClientData <i>clientData</i>,
        int <i>x</i>,
        int <i>y</i>,
        int <i>width</i>,
        int <i>height</i>,
        int <i>imageWidth</i>,
        int <i>imageHeight</i>);</pre><p>The <i>clientData</i> argument to <i>changeProc</i> is the same as the <i>clientData</i> argument to <b>Tk_GetImage</b>. It is usually a pointer to the widget record for the widget or some other data structure managed by the widget. The arguments <i>x</i>, <i>y</i>, <i>width</i>, and <i>height</i> identify a region within the image that must be redisplayed; they are specified in pixels measured from the upper-left corner of the image. The arguments <i>imageWidth</i> and <i>imageHeight</i> give the image's (new) size.</p><h2>SEE ALSO</h2>
<p>Tk_CreateImageType</p> <h2>KEYWORDS</h2>
<p>images, redisplay</p>
