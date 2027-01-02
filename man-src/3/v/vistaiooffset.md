---
title: "VistaIOOffset(3)"
name: "vistaiooffset"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiooffset/"
description: "VistaIOOffset, VistaIOOffsetOf – determine the byte offset of a structure field"
---

<p>VistaIOOffset, VistaIOOffsetOf – determine the byte offset of a structure field</p> <h2>SYNTAX</h2>
<pre><b>#include &lt;vistaio.h&gt;</b></pre>
<pre><b>size_t VistaIOOffset (</b><i>pointer_type</i><b>, </b><i>field_name</i><b>)</b></pre> <pre>Type <i>pointer_type</i>;
Field <i>field_name</i>;</pre> <pre><b>size_t VistaIOOffsetOf (</b><i>struct_type</i><b>, </b><i>field_name</i><b>)</b></pre> <pre>Type <i>struct_type</i>;
Field <i>field_name</i>;</pre>  <h2>ARGUMENTS</h2>
<dl> 
<dt><i>field_name</i></dt> 
<dd>Specifies the name of a structure field for which to calculate the byte offset.</dd> 
<dt><i>pointer_type</i></dt> 
<dd>Specifies a type that is declared as a pointer to a structure.</dd> 
<dt><i>struct_type</i></dt> 
<dd>Specifies a type that is declared as a structure.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>VistaIOOffset</b> and <b>VistaIOOffsetOf</b> macros return the byte offset of the <i>field_name</i> field within its structure.</p>  <h2>NOTES</h2>
<p>These are equivalent to the X Toolkit macros <b>XtOffset</b>(3Xt) and <b>XtOffsetOf</b>(3Xt). ANSI C defines an <b>offsetof</b> macro, which is to be preferred over any of these.</p>
