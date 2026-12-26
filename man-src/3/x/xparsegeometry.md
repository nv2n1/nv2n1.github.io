---
title: "xparsegeometry(3)"
name: "xparsegeometry"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xparsegeometry/"
description: "XParseGeometry, XWMGeometry – parse window geometry"
---

<p>XParseGeometry, XWMGeometry – parse window geometry</p> <h2>SYNTAX</h2>
<p>int XParseGeometry(_Xconst char *<i>parsestring</i>, int *<i>x_return</i>, int *<i>y_return</i>, unsigned int *<i>width_return</i>, unsigned int *<i>height_return</i>);</p>
<p>int XWMGeometry(Display *<i>display</i>, int <i>screen</i>, _Xconst char *<i>user_geom</i>, _Xconst char *<i>def_geom</i>, unsigned int <i>bwidth</i>, XSizeHints *<i>hints</i>, int *<i>x_return</i>, int *<i>y_return</i>, int *<i>width_return</i>, int *<i>height_return</i>, int *<i>gravity_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>position</i></dt> 
<dd></dd> 
<dt><i>default_position</i></dt> 
<dd>Specify the geometry specifications.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>fheight</i></dt> 
<dd></dd> 
<dt><i>fwidth</i></dt> 
<dd>Specify the font height and width in pixels (increment size).</dd> 
<dt><i>parsestring</i></dt> 
<dd>Specifies the string you want to parse.</dd> 
<dt><i>screen</i></dt> 
<dd>Specifies the screen.</dd> 
<dt><i>width_return</i></dt> 
<dd></dd> 
<dt><i>height_return</i></dt> 
<dd>Return the width and height determined.</dd> 
<dt><i>xadder</i></dt> 
<dd></dd> 
<dt><i>yadder</i></dt> 
<dd>Specify additional interior padding needed in the window.</dd> 
<dt><i>x_return</i></dt> 
<dd></dd> 
<dt><i>y_return</i></dt> 
<dd>Return the x and y offsets.</dd> 
<dt><i>bwidth</i></dt> 
<dd>Specifies the border width.</dd> 
<dt><i>hints</i></dt> 
<dd>Specifies the size hints for the window in its normal state.</dd> 
<dt><i>def_geom</i></dt> 
<dd>Specifies the application's default geometry or NULL.</dd> 
<dt><i>gravity_return</i></dt> 
<dd>Returns the window gravity.</dd> 
<dt><i>user_geom</i></dt> 
<dd>Specifies the user-specified geometry or NULL.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>By convention, X applications use a standard string to indicate window size and placement. <b>XParseGeometry</b> makes it easier to conform to this standard because it allows you to parse the standard window geometry. Specifically, this function lets you parse strings of the form:</p>

<pre>[=][&lt;<i>width</i>&gt;{xX}&lt;<i>height</i>&gt;][{+-}&lt;<i>xoffset</i>&gt;{+-}&lt;<i>yoffset</i>&gt;]
</pre>
<p>The fields map into the arguments associated with this function. (Items enclosed in &lt;&gt; are integers, items in [] are optional, and items enclosed in {} indicate “choose one of.” Note that the brackets should not appear in the actual string.) If the string is not in the Host Portable Character Encoding, the result is implementation-dependent.</p>
<p>The <b>XParseGeometry</b> function returns a bitmask that indicates which of the four values (width, height, xoffset, and yoffset) were actually found in the string and whether the x and y values are negative. By convention, -0 is not equal to +0, because the user needs to be able to say “position the window relative to the right or bottom edge.” For each value found, the corresponding argument is updated. For each value not found, the argument is left unchanged. The bits are represented by <b>XValue</b>, <b>YValue</b>, <b>WidthValue</b>, <b>HeightValue</b>, <b>XNegative</b>, or <b>YNegative</b> and are defined in <b>X11/Xutil.h</b>. They will be set whenever one of the values is defined or one of the signs is set.</p>
<p>If the function returns either the <b>XValue</b> or <b>YValue</b> flag, you should place the window at the requested position.</p>
<p>The <b>XWMGeometry</b> function combines any geometry information (given in the format used by <b>XParseGeometry</b>) specified by the user and by the calling program with size hints (usually the ones to be stored in WM_NORMAL_HINTS) and returns the position, size, and gravity (<b>NorthWestGravity</b>, <b>NorthEastGravity</b>, <b>SouthEastGravity</b>, or <b>SouthWestGravity</b>) that describe the window. If the base size is not set in the <b>XSizeHints</b> structure, the minimum size is used if set. Otherwise, a base size of zero is assumed. If no minimum size is set in the hints structure, the base size is used. A mask (in the form returned by <b>XParseGeometry</b>) that describes which values came from the user specification and whether or not the position coordinates are relative to the right and bottom edges is returned. Note that these coordinates will have already been accounted for in the x_return and y_return values.</p>
<p>Note that invalid geometry specifications can cause a width or height of zero to be returned. The caller may pass the address of the hints win_gravity field as gravity_return to update the hints directly.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xsetwmproperties/">XSetWMProperties</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
