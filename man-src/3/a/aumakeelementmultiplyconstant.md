---
title: "AuMakeElementMultiplyConstant(3)"
name: "aumakeelementmultiplyconstant"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementmultiplyconstant/"
description: "AuMakeElementMultiplyConstant"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementMultiplyConstant</b> - initialize a MultiplyConstant element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementMultiplyConstant(element, input, constant)
AuElement *element; /* RETURN */
unsigned short input;
AuFixedPoint constant;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>input</i></dt> 
<dd>Specifies the index of the element to supply the audio data for this element.</dd> 
<dt><i>constant</i></dt> 
<dd>Specifies the fixed point value that each sample from the input will be multiplied by. Fixed point values can be constructed with <b>AuFixedPointFromSum</b> and <b>AuFixedPointFromFraction</b>.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementMultiplyConstant</b> sets the <i>type</i> of <i>element</i> to <b>AuElementTypeMultiplyConstant</b> and initializes the <i>multiplyconstant</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementMultiplyConstant</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementSum</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
