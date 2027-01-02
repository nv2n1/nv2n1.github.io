---
title: "ttdebug(1)"
name: "ttdebug"
section: "1"
letter: "t"
url: "/docs/linux/man/1-ttdebug/"
description: "ttdebug – a TrueType bytecode debugger"
---

<p>ttdebug – a TrueType bytecode debugger</p> <h2>SYNOPSIS</h2>
<pre><code>ttdebug [options] index size font</code></pre><h2>DESCRIPTION</h2>
<p><b>ttdebug</b> is an interactive TrueType bytecode debugger working in a terminal. Its spartanic interface faintly resembles debuggers like <b>gdb</b>.</p>
<p>For the specified <i>font</i>, a glyph with the given <i>index</i> and <i>size</i> is loaded, making it possible to trace the bytecode execution step by step.</p>
<p>This program is part of the FreeType demos package.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-I </b><i>ver</i></dt> 
<dd>Use TrueType interpreter version <i>ver</i>. Available versions are depending on compilation options of FreeType; call <b>ttdebug</b> without an argument to get the actual list.</dd> 
<dt><b>-f </b><i>face_index</i></dt> 
<dd>To access member font <i>face_index</i> (default zero) in TTCs.</dd> 
<dt><b>-a</b><i> axis1</i><b>,</b><i>axis2</i><b>,</b><i>...</i></dt> 
<dd>Specify the design coordinates for each variation axis at start-up.</dd> 
<dt><b>-v</b></dt> 
<dd>Show version.</dd>
</dl>
