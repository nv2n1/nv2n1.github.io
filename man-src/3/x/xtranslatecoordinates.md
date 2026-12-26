---
title: "xtranslatecoordinates(3)"
name: "xtranslatecoordinates"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtranslatecoordinates/"
description: "XTranslateCoordinates – translate window coordinates"
---

<p>XTranslateCoordinates – translate window coordinates</p> <h2>SYNTAX</h2>
<p>Bool XTranslateCoordinates(Display *<i>display</i>, Window <i>src_w</i>, <i>dest_w</i>, int <i>src_x</i>, int <i>src_y</i>, int *<i>dest_x_return</i>, int *<i>dest_y_return</i>, Window *<i>child_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>child_return</i></dt> 
<dd>Returns the child if the coordinates are contained in a mapped child of the destination window.</dd> 
<dt><i>dest_w</i></dt> 
<dd>Specifies the destination window.</dd> 
<dt><i>dest_x_return</i></dt> 
<dd></dd> 
<dt><i>dest_y_return</i></dt> 
<dd>Return the x and y coordinates within the destination window.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>src_w</i></dt> 
<dd>Specifies the source window.</dd> 
<dt><i>src_x</i></dt> 
<dd></dd> 
<dt><i>src_y</i></dt> 
<dd>Specify the x and y coordinates within the source window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>If <b>XTranslateCoordinates</b> returns <b>True</b>, it takes the src_x and src_y coordinates relative to the source window's origin and returns these coordinates to dest_x_return and dest_y_return relative to the destination window's origin. If <b>XTranslateCoordinates</b> returns <b>False</b>, src_w and dest_w are on different screens, and dest_x_return and dest_y_return are zero. If the coordinates are contained in a mapped child of dest_w, that child is returned to child_return. Otherwise, child_return is set to <b>None</b>.</p>
<p><b>XTranslateCoordinates</b> can generate a <b>BadWindow</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadWindow</b></dt> 
<dd>A value for a Window argument does not name a defined Window.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>Xlib - C Language X Interface</i></p>
