---
title: "xquerybestcursor(3)"
name: "xquerybestcursor"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xquerybestcursor/"
description: "XRecolorCursor, XFreeCursor, XQueryBestCursor – manipulate cursors"
---

<p>XRecolorCursor, XFreeCursor, XQueryBestCursor – manipulate cursors</p> <h2>SYNTAX</h2>
<p>int XRecolorCursor(Display *<i>display</i>, Cursor <i>cursor</i>, XColor *<i>foreground_color</i>, XColor *<i>background_color</i>);</p>
<p>int XFreeCursor(Display *<i>display</i>, Cursor <i>cursor</i>);</p>
<p>Status XQueryBestCursor(Display *<i>display</i>, Drawable <i>d</i>, unsigned int <i>width</i>, unsigned int <i>height</i>, unsigned int *<i>width_return</i>, unsigned int *<i>height_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>background_color</i></dt> 
<dd>Specifies the RGB values for the background of the source.</dd> 
<dt><i>cursor</i></dt> 
<dd>Specifies the cursor.</dd> 
<dt><i>d</i></dt> 
<dd>Specifies the drawable, which indicates the screen.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>foreground_color</i></dt> 
<dd>Specifies the RGB values for the foreground of the source.</dd> 
<dt><i>width</i></dt> 
<dd></dd> 
<dt><i>height</i></dt> 
<dd>Specify the width and height of the cursor that you want the size information for.</dd> 
<dt><i>width_return</i></dt> 
<dd></dd> 
<dt><i>height_return</i></dt> 
<dd>Return the best width and height that is closest to the specified width and height.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XRecolorCursor</b> function changes the color of the specified cursor, and if the cursor is being displayed on a screen, the change is visible immediately. The pixel members of the <b>XColor</b> structures are ignored; only the RGB values are used.</p>
<p><b>XRecolorCursor</b> can generate a <b>BadCursor</b> error.</p>
<p>The <b>XFreeCursor</b> function deletes the association between the cursor resource ID and the specified cursor. The cursor storage is freed when no other resource references it. The specified cursor ID should not be referred to again.</p>
<p><b>XFreeCursor</b> can generate a <b>BadCursor</b> error.</p>
<p>Some displays allow larger cursors than other displays. The <b>XQueryBestCursor</b> function provides a way to find out what size cursors are actually possible on the display. It returns the largest size that can be displayed. Applications should be prepared to use smaller cursors on displays that cannot support large ones.</p>
<p><b>XQueryBestCursor</b> can generate a <b>BadDrawable</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadCursor</b></dt> 
<dd>A value for a Cursor argument does not name a defined Cursor.</dd> 
<dt><b>BadDrawable</b></dt> 
<dd>A value for a Drawable argument does not name a defined Window or Pixmap.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcreatecolormap/">XCreateColormap</a></b>(3), <b><a href="/docs/linux/man/3-xcreatefontcursor/">XCreateFontCursor</a></b>(3), <b><a href="/docs/linux/man/3-xdefinecursor/">XDefineCursor</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
