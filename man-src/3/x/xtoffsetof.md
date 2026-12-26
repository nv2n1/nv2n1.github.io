---
title: "xtoffsetof(3)"
name: "xtoffsetof"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtoffsetof/"
description: "XtOffset, XtOffsetOf, XtNumber – determine the byte offset or number of array elements"
---

<p>XtOffset, XtOffsetOf, XtNumber – determine the byte offset or number of array elements</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>Cardinal XtOffset(Type <i>pointer_type</i>, Field <i>field_name</i>);</p>
<p>Cardinal XtOffsetOf(Type <i>structure_type</i>, Field <i>field_name</i>);</p>
<p>Cardinal XtNumber(ArrayVariable <i>array</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>array</i></dt> 
<dd>Specifies a fixed-size array.</dd> 
<dt><i>field_name</i></dt> 
<dd>Specifies the name of the field for which to calculate the byte offset.</dd> 
<dt><i>pointer_type</i></dt> 
<dd>Specifies a type that is declared as a pointer to the structure.</dd> 
<dt><i>structure_type</i></dt> 
<dd>Specifies a type that is declared as a structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtOffset</b> macro is usually used to determine the offset of various resource fields from the beginning of a widget and can be used at compile time in static initializations.</p>
<p>The <b>XtOffsetOf</b> macro expands to a constant expression that gives the offset in bytes to the specified structure member from the beginning of the structure. It is normally used to statically initialize resource lists and is more portable than <b>XtOffset</b>, which serves the same function.</p>
<p>The <b>XtNumber</b> macro returns the number of elements in the specified argument lists, resources lists, and other counted arrays.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtgetresourcelist/">XtGetResourceList</a>(3), <a href="/docs/linux/man/3-xtsetarg/">XtSetArg</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
