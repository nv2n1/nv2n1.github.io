---
title: "xquerybeststipple(3)"
name: "xquerybeststipple"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xquerybeststipple/"
description: "XQueryBestSize, XQueryBestTile, XQueryBestStipple – determine efficient sizes"
---

<p>XQueryBestSize, XQueryBestTile, XQueryBestStipple – determine efficient sizes</p> <h2>SYNTAX</h2>
<p>Status XQueryBestSize(Display *<i>display</i>, int <i>class</i>, Drawable <i>which_screen</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int *<i>width_return</i>, unsigned int *<i>height_return</i>);</p>
<p>Status XQueryBestTile(Display *<i>display</i>, Drawable <i>which_screen</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int *<i>width_return</i>, unsigned int *<i>height_return</i>);</p>
<p>Status XQueryBestStipple(Display *<i>display</i>, Drawable <i>which_screen</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int *<i>width_return</i>, unsigned int *<i>height_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>class</i></dt> 
<dd>Specifies the class that you are interested in. You can pass <b>TileShape</b>, <b>CursorShape</b>, or <b>StippleShape</b>.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height.</dd> 
<dt><i>which_screen</i></dt> 
<dd>Specifies any drawable on the screen.</dd> 
<dt><i>width_return</i></dt> 
<dd></dd> 
<dt><i>height_return</i></dt> 
<dd>Return the width and height of the object best supported by the display hardware.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XQueryBestSize</b> function returns the best or closest size to the specified size. For <b>CursorShape</b>, this is the largest size that can be fully displayed on the screen specified by which_screen. For <b>TileShape</b>, this is the size that can be tiled fastest. For <b>StippleShape</b>, this is the size that can be stippled fastest. For <b>CursorShape</b>, the drawable indicates the desired screen. For <b>TileShape</b> and <b>StippleShape</b>, the drawable indicates the screen and possibly the window class and depth. An <b>InputOnly</b> window cannot be used as the drawable for <b>TileShape</b> or <b>StippleShape</b>, or a <b>BadMatch</b> error results.</p>
<p><b>XQueryBestSize</b> can generate <b>BadDrawable</b>, <b>BadMatch</b>, and <b>BadValue</b> errors.</p>
<p>The <b>XQueryBestTile</b> function returns the best or closest size, that is, the size that can be tiled fastest on the screen specified by which_screen. The drawable indicates the screen and possibly the window class and depth. If an <b>InputOnly</b> window is used as the drawable, a <b>BadMatch</b> error results.</p>
<p><b>XQueryBestTile</b> can generate <b>BadDrawable</b> and <b>BadMatch</b> errors.</p>
<p>The <b>XQueryBestStipple</b> function returns the best or closest size, that is, the size that can be stippled fastest on the screen specified by which_screen. The drawable indicates the screen and possibly the window class and depth. If an <b>InputOnly</b> window is used as the drawable, a <b>BadMatch</b> error results.</p>
<p><b>XQueryBestStipple</b> can generate <b>BadDrawable</b> and <b>BadMatch</b> errors.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadMatch</b></dt> 
<dd>An <b>InputOnly</b> window is used as a Drawable.</dd> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd> 
<dt><b>BadMatch</b></dt> 
<dd>The values do not exist for an <b>InputOnly</b> window.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreategc/">XCreateGC</a></b>(3), <b><a href="/docs/linux/man/3-xsetarcmode/">XSetArcMode</a></b>(3), <b><a href="/docs/linux/man/3-xsetcliporigin/">XSetClipOrigin</a></b>(3), <b><a href="/docs/linux/man/3-xsetfillstyle/">XSetFillStyle</a></b>(3), <b><a href="/docs/linux/man/3-xsetfont/">XSetFont</a></b>(3), <b><a href="/docs/linux/man/3-xsetlineattributes/">XSetLineAttributes</a></b>(3), <b><a href="/docs/linux/man/3-xsetstate/">XSetState</a></b>(3), <b><a href="/docs/linux/man/3-xsettile/">XSetTile</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
