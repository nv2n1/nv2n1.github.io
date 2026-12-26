---
title: "xttranslatecoords(3)"
name: "xttranslatecoords"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xttranslatecoords/"
description: "XtTranslateCoords – translate widget coordinates"
---

<p>XtTranslateCoords – translate widget coordinates</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtTranslateCoords(Widget <i>w</i>, Position <i>x</i>, Position <i>y</i>, Position *<i>rootx_return</i>, Position *<i>rooty_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>rootx_return</i></dt> 
<dd></dd> 
<dt><i>rooty_return</i></dt> 
<dd>Returns the root-relative x and y coordinates.</dd> 
<dt><i>x</i></dt> 
<dd></dd> 
<dt><i>y</i></dt> 
<dd>Specify the widget-relative x and y coordinates.</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>While <b>XtTranslateCoords</b> is similar to the Xlib <b>XTranslateCoordinates</b> function, it does not generate a server request because all the required information already is in the widget's data structures.</p> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
