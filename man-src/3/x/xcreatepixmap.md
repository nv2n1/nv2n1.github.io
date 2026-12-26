---
title: "xcreatepixmap(3)"
name: "xcreatepixmap"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcreatepixmap/"
description: "XCreatePixmap, XFreePixmap – create or destroy pixmaps"
---

<p>XCreatePixmap, XFreePixmap – create or destroy pixmaps</p> <h2>SYNTAX</h2>
<p>Pixmap XCreatePixmap(Display *<i>display</i>, Drawable <i>d</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int <i>depth</i>);</p>
<p>int XFreePixmap(Display *<i>display</i>, Pixmap <i>pixmap</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>d</i></dt> 
<dd>Specifies which screen the pixmap is created on.</dd> 
<dt><i>depth</i></dt> 
<dd>Specifies the depth of the pixmap.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>pixmap</i></dt> 
<dd>Specifies the pixmap.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height, which define the dimensions of the pixmap.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XCreatePixmap</b> function creates a pixmap of the width, height, and depth you specified and returns a pixmap ID that identifies it. It is valid to pass an <b>InputOnly</b> window to the drawable argument. The width and height arguments must be nonzero, or a <b>BadValue</b> error results. The depth argument must be one of the depths supported by the screen of the specified drawable, or a <b>BadValue</b> error results.</p>
<p>The server uses the specified drawable to determine on which screen to create the pixmap. The pixmap can be used only on this screen and only with other drawables of the same depth (see <b>XCopyPlane</b> for an exception to this rule). The initial contents of the pixmap are undefined.</p>
<p><b>XCreatePixmap</b> can generate <b>BadAlloc</b>, <b>BadDrawable</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XFreePixmap</b> function first deletes the association between the pixmap ID and the pixmap. Then, the X server frees the pixmap storage when there are no references to it. The pixmap should never be referenced again.</p>
<p><b>XFreePixmap</b> can generate a <b>BadPixmap</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadPixmap</b></dt> 
<dd>A value for a Pixmap argument does not name a defined Pixmap.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcopyarea/">XCopyArea</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
