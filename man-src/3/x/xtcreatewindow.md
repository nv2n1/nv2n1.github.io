---
title: "xtcreatewindow(3)"
name: "xtcreatewindow"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtcreatewindow/"
description: "XtCreateWindow – window creation convenience function"
---

<p>XtCreateWindow – window creation convenience function</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>void XtCreateWindow(Widget <i>w</i>, unsigned int <i>window_class</i>, Visual *<i>visual</i>, XtValueMask <i>value_mask</i>, XSetWindowAttributes *<i>attributes</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>attributes</i></dt> 
<dd>Specifies the window attributes to use in the <b>XCreateWindow</b> call.</dd> 
<dt><i>value_mask</i></dt> 
<dd>Specifies which attribute fields to use.</dd> 
<dt><i>visual</i></dt> 
<dd>Specifies the visual type (usually <b>CopyFromParent</b>).</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget that is used to set the x,y coordinates and so on.</dd> 
<dt><i>window_class</i></dt> 
<dd>Specifies the Xlib window class (for example, <b>InputOutput</b>, <b>InputOnly</b>, or <b>CopyFromParent</b>).</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtCreateWindow</b> function calls the Xlib <b>XCreateWindow</b> function with values from the widget structure and the passed parameters. Then, it assigns the created window to the widget's window field.</p>
<p><b>XtCreateWindow</b> evaluates the following fields of the <b>Core</b> widget structure:</p>
<ul> <li>depth</li> <li>screen</li> <li>parent -&gt; core.window</li> <li>x</li> <li>y</li> <li>width</li> <li>height</li> <li>border_width</li>
</ul> <h2>SEE ALSO</h2>
<p><i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
