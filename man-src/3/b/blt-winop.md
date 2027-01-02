---
title: "blt::winop(3)"
name: "blt-winop"
section: "3"
letter: "b"
url: "/docs/linux/man/3-blt-winop/"
description: "winop – Perform assorted window and image operations"
---

<p>winop – Perform assorted window and image operations</p> <h2>SYNOPSIS</h2>
<p>winop changes window</p><p>winop gradients leftcolor rightcolor gradients</p><p>winop image subcommand ...</p><p>winop image alpha srcImage destImage color</p><p>winop image colors ?-alpha? srcImage</p><p>winop image convolve srcImage destImage filter</p><p>winop image gradient image leftcolor rightcolor ...</p><p>winop image merge srcImage1 srcImage2 destImage ?alpha? ?...?</p><p>winop image mirror srcImage1 destImage ?x|y|xy|tile|outer|inner?</p><p>winop image quantize srcImage destImage ?nColors?</p><p>winop image readjpeg filename photoname</p><p>winop image resample srcImage destImage ?horizFilter? ?vertFilter?</p><p>winop image rotate srcImage destImage angle</p><p>winop image subsample srcImage destImage x y width height ?horizFilter? ?vertFilter?</p><p>winop lower ?window?...</p><p>winop map ?window?...</p><p>winop move window x y</p><p>winop query</p><p>winop raise ?window?...</p><p>winop snap window photoName ?width height ?</p><p>winop unmap ?window?...</p><p>winop warpto ?window?</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The <b>winop</b> command performs various window and image operations on Tk windows using low-level Xlib function calls to work around window manager pecularities.</p> <h2>INTRODUCTION</h2>
<p>Tk has several commands for manipulating its windows: <b>raise</b>, <b>lower</b>, <b>wm</b>, etc. These commands ask the window manager to perform operations on Tk windows. In some cases, a particular window manager won't perform the operation as expected.</p>
<p>For example, if you positioned a toplevel window using <b>wm geometry</b>, the window may not actually be at those particular coordinates. The position of the window may be offset by dimensions of the title bar added by the window manager.</p>
<p>In situations like these, the <b>winop</b> command can be used to workaround these difficulties. Instead, it makes low-level Xlib (such <b>XRaiseWindow</b> and <b>XMapWindow</b>) calls to perform these operations.</p> <pre>
toplevel .top
wm withdraw .top
# Set the geometry to make the window manager 
# place the window.
wm geometry .top +100+100
# Move the window to the desired location
# and &quot;update&quot; to force the window manager
# to recognize it.
winop move .top 100 100
update 
wm deiconify .top
winop move .top 100 100</pre>  <h2>OPERATIONS</h2>
<p>The following operations are available for the <b>winop</b> command:</p>
<dl> 
<dt><b>winop changes</b> <i>window</i></dt> 
<dd>Realize window.</dd> 
<dt><b>winop image</b> <i>subcommand</i> ...</dt> 
<dd>Image sub-commands.</dd>
</dl> <dl> 
<dt><b>winop image alpha </b> ?-shift? <i>srcImage</i> <i>destImage</i> <i>color</i> ?<i>alpha</i>? ?<i>withalpha</i>?</dt> 
<dd>Set image pixels of the given color to transparent. If an alpha value is not given, it defaults to <b>0</b> (meaning transparent). An alpha of 255 is used for solid. The <i>srcImage</i> and <i>destImage</i> may be the same. If the <i>color</i> is <b>*</b> any color is matched. If <i>color</i> is prefixed with <b>!</b> match is inverted.</dd> 
<dt><b>winop gradients</b> <i>leftcolor</i> <i>rightcolor</i> <i>width</i></dt> 
<dd>Return a list of <i>width</i> colors that graduate from <i>leftcolor</i> to the color just before <i>rightcolor</i>. Note that the last color in the returned list is not <i>rightcolor</i>. A typical use for this is calculating shadow colors.</dd> 
<dt><b>winop image blur</b> <i>srcImage dstImage</i> ?<i>radius</i>?</dt> 
<dd>Blur an image using gaussian blur.</dd> 
<dt><b>winop image colors</b> ?<b>-alpha</b>? ?<b>-count</b>? <i>srcImage</i></dt> 
<dd>Return list of distinct colors. If -alpha is given, the alpha is appended to each color after a colon, eg <i>#FF0000:00</i>. If <b>-count</b> is given, returns color/count pairs.</dd> 
<dt><b>winop image convolve</b> <i>srcImage</i> <i>destImage</i> <i>filter</i></dt> 
<dd>Convolve an image: filter is a list of numbers. The <i>srcImage</i> and <i>destImage</i> may be the same.</dd> 
<dt><b>winop image gradient</b> <i>image</i> <i>leftcolor</i> <i>rightcolor</i> ...</dt> 
<dd>Generate a gradient from left to right into <i>image</i>. The following options are available:</dd>
</dl> <dl> 
<dt><b>-type halfsine|sine|linear|rectangular|radial|split|blank</b></dt> 
<dd>Set the type of gradient. The default is <b>sine</b>.</dd> 
<dt><b>-skew N</b></dt> 
<dd>The <i>skew</i> determines the initial fraction of the image that the gradient occupies, after which only rightcolor is used. The skew must be &gt; 0 and &lt;= 1.0. The default value is <i>1.0</i>, meaning not skewed.</dd> 
<dt><b>-slant N</b></dt> 
<dd>Make the gradient slant where a value of 1.0 slants at 45 degrees. The value must be between -100.0 and 100.0.</dd> 
<dt><b>-mathval N</b></dt> 
<dd>Curve the gradient by passing the <i>Y</i> position to the function <i>-mathfunc</i>. The value must be between -100.0 and 100.0 (typically 1.0). The default is <b>0.0</b>, which means disabled.</dd> 
<dt><b>-mathfunc X</b></dt> 
<dd>Function to use with <i>-mathval</i>. The default value is <b>sin</b>. The value must be one of: <b>sin cos tan sinh cosh tanh asin acos atan log log10 exp sqrt rand circle</b>.</dd> 
<dt><b>-rand N</b></dt> 
<dd>Add small random purturbations to gradient to avoid striation lines. The value must be between 0.0 and 0.1.</dd> 
<dt><b>-height N</b></dt> 
<dd>Change the image height.</dd> 
<dt><b>-width N</b></dt> 
<dd>Change the image width.</dd>
</dl> <dl> 
<dt><b>winop image merge</b> <i>srcImage1</i> <i>srcImage2</i> <i>destImage</i> ?<i>opacity</i>? ?<i>opacity2</i>?</dt> 
<dd>Merge two images with alpha blending. The default ?<i>opacity</i>? is 0.5, and the default for ?<i>opacity2</i>? is 1.0 - ?<i>opacity</i>?.</dd> 
<dt><b>winop image mirror</b> <i>srcImage1</i> <i>destImage</i> ?<i>x|y|xy|tile|outer|inner</i>? ?halo?</dt> 
<dd>Flips an image on axis x, y or xy. The <i>tile</i> option results in a double size image with mirror copies appended to generate a tile-able image. The <i>outer</i> option is used to resize an image while preserving the outside border by <i>halo</i> pixels (default is 16). The <i>inner</i> option copies from the center of source keeping it centered. These last 2 are used implicitly by <b>blt::tile::button -bdtile</b>, etc. The <i>srcImage1</i> and <i>destImage</i> must not be the same if using <i>tile</i>, <i>inner</i> or <i>outer</i>. The default is <b>xy</b>.</dd> 
<dt><b>winop image quantize</b> <i>srcImage</i> <i>destImage</i> ?<i>nColors</i>?</dt> 
<dd>Limit number of colors in image. Default 1. The <i>srcImage</i> and <i>destImage</i> may be the same.</dd> 
<dt><b>winop image readjpeg</b> <i>filename</i> <i>photoname</i></dt> 
<dd>Read a jpeg image using libjpeg. IMG makes this obsolete (and thus probably not builtin).</dd> 
<dt><b>winop image recolor</b> <i>srcImage</i> <i>destImage</i> <i>oldColor</i> <i>newColor</i> ?<i>alpha</i>?</dt> 
<dd>Change pixels from <i>oldColor</i> to <i>newColor</i>. If ?<i>alpha</i>? is not given it defaults to 255 (opaque). The <i>srcImage</i> and <i>destImage</i> may be the same.</dd> 
<dt><b>winop image resample</b> <i>srcImage</i> <i>destImage</i> ?<i>horizFilter</i>? ?<i>vertFilter</i>?</dt> 
<dd>Resample an image. If <i>srcImage</i> and <i>destImage</i> are the same size, just makes a copy. Otherwise the image is resized to the size of <i>destImage</i>, possibly wih filtering. Filters are one of: <b>bell bessel box bspline catrom default dummy gauss8</b> <b>gaussian gi lanczos3 mitchell none sinc triangle</b>. The <i>destImage</i> must be greater than 1x1.</dd> 
<dt><b>winop image rotate</b> <i>srcImage</i> <i>destImage</i> <i>angle</i></dt> 
<dd>Rotate an image. The <i>srcImage</i> and <i>destImage</i> may be the same.</dd> 
<dt><b>winop image subsample</b> <i>srcImage</i> <i>destImage</i> <i>x</i> <i>y</i> <i>width</i> <i>height</i> ?<i>horizFilter</i>? ?<i>vertFilter</i>?</dt> 
<dd>Resample area of an image. See resample.</dd> 
<dt><b>winop image trans</b> <i>image x y</i> ?<i>alpha</i>?</dt> 
<dd>Get or set the integer alpha value within an image.</dd>
</dl> <dl> 
<dt><b>winop lower</b> ?<i>window</i>?...</dt> 
<dd>Lowers <i>window</i> to the bottom of the X window stack. <i>Window</i> is the path name of a Tk window.</dd> 
<dt><b>winop map</b> ?<i>window</i>?...</dt> 
<dd>Maps <i>window</i> on the screen. <i>Window</i> is the path name of a Tk window. If <i>window</i> is already mapped, this command has no effect.</dd> 
<dt><b>winop move </b><i>window x y</i></dt> 
<dd>Move <i>window</i> to the screen location specified by <i>x</i> and <i>y</i>. <i>Window</i> is the path name of a Tk window, while <i>x</i> and <i>y</i> are screen coordinates. This command returns the empty string.</dd> 
<dt><b>winop query</b></dt> 
<dd>Query pointer position. Returns @X,Y.</dd> 
<dt><b>winop raise</b> ?<i>window</i>?...</dt> 
<dd>Raises <i>window</i> to the top of the X window stack. <i>Window</i> must be a valid path name of a Tk window. This command returns the empty string.</dd> 
<dt><b>winop snap </b><i>window photoName</i> ?<i>width height</i>?</dt> 
<dd>Takes a snapshot of the <i>window</i> and stores the contents in the photo image <i>photoName</i>. <i>Window</i> is the valid path name of a Tk window which must be totally visible (unobscured). <i>PhotoName</i> is the name of a Tk photo image which must already exist. This command can fail if the window is obscured in any fashion, such as covered by another window or partially offscreen. In that case, an error message is returned. If <i>width</i> or <i>height</i> is given, the image is resampled to the given size.</dd> 
<dt><b>winop unmap</b> ?<i>window</i>?...</dt> 
<dd>Unmaps <i>window</i> from the screen. <i>Window</i> is the path name of a Tk window.</dd> 
<dt><b>winop warpto</b> ?<i>window</i>?</dt> 
<dd>Warps the pointer to <i>window</i>. <i>Window</i> is the path name of a Tk window which must be mapped. If <i>window</i> is in the form <i>@x,y</i>, where <i>x</i> and <i>y</i> are root screen coordinates, the pointer is warped to that location on the screen. <p>[<i>I've never heard a good case for warping the pointer in an</i> <i>application. It can be useful for testing, but in applications, it's</i> <i>always a bad idea. Simply stated, the user owns the pointer, not the</i> <i>application. If you have an application that needs it, I'd like to</i> <i>hear about it.</i>]</p> <p>If no <i>window</i> argument is present the current location of the pointer is returned. The location is returned as a list in the form &quot;<i>x y</i>&quot;, where <i>x</i> and <i>y</i> are the current coordinates of the pointer.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>window, map, raise, lower, pointer, warp</p>
