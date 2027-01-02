---
title: "AuMakeElementAddConstant(3)"
name: "aumakeelementaddconstant"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementaddconstant/"
description: "AuMakeElementAddConstant"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementAddConstant</b> - initialize an AddConstant element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementAddConstant(element, input, constant)
AuElement *element; /* RETURN */
unsigned short input;
AuFixedPoint constant;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>input</i></dt> 
<dd>Specifies the index of the element to supply the audio data for this element.</dd> 
<dt><i>constant</i></dt> 
<dd>Specifies the fixed point value to be added to each sample from <i>input</i>. Fixed point values can be constructed with <b>AuFixedPointFromSum</b> and <b>AuFixedPointFromFraction</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementAddConstant</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeAddConstant</b> and initializes the <i>addconstant</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementAddConstant</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
