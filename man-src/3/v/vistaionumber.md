---
title: "VistaIONumber(3)"
name: "vistaionumber"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaionumber/"
description: "VistaIONumber – determine the number of array elements"
---

<p>VistaIONumber – determine the number of array elements</p> <h2>SYNTAX</h2>
<pre><b>#include &lt;vistaio.h&gt;</b></pre>
<pre><b>size_t VistaIONumber (</b><i>array</i><b>)</b></pre> <pre>ArrayVariable <i>array</i>;</pre>  <h2>ARGUMENTS</h2>
<dl> 
<dt><i>array</i></dt> 
<dd>Specifies a fixed-size array.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>VistaIONumber</b> macro returns the number of elements in the specified array (computed as the size of the array divided by the size of an array element).</p>  <h2>NOTES</h2>
<p>It is equivalent to the X Toolkit macro <b>XtNumber</b>(3Xt).</p>
