---
title: "VistaIOCopy(3)"
name: "vistaiocopy"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vistaiocopy/"
description: "VistaIOCopy, VistaIOZero – copy or zero an array"
---

<p>VistaIOCopy, VistaIOZero – copy or zero an array</p> <h2>SYNTAX</h2>
<pre><b>#include &lt;vistaio.h&gt;</b></pre>
<pre><b>void VistaIOCopy (</b><i>from</i><b>, </b><i>to</i><b>, </b><i>nels</i><b>)</b></pre> <pre><i>type</i> *<i>from</i>, *<i>to</i>;
size_t <i>nels</i>;</pre> <pre><b>void VistaIOZero (</b><i>array</i><b>, </b><i>nels</i><b>)</b></pre> <pre><i>type</i> *<i>array</i>;
size_t <i>nels</i>;</pre> 
<p>where <i>type</i> is any C type.</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>from</i>, <i>to</i>, <i>array</i></dt> 
<dd>Each specifies a pointer to the first element of an array of <i>type</i>.</dd> 
<dt><i>nels</i></dt> 
<dd>Specifies the number of array elements.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>VistaIOCopy</b> macro copies <i>nels</i> array elements (each of type <i>type</i>) from <i>from</i> to <i>to</i>.</p>
<p>The <b>VistaIOZero</b> macro writes zeros into <i>nels</i> array elements (each of type <i>type</i>) beginning at <i>array</i>.</p>
