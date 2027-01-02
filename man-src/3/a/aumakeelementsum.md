---
title: "AuMakeElementSum(3)"
name: "aumakeelementsum"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aumakeelementsum/"
description: "AuMakeElementSum"
---

<h2><b>Name</b></h2>
<p><b>AuMakeElementSum</b> - initialize an Sum element</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
AuMakeElementSum(element, num_inputs, inputs)
AuElement *element; /* RETURN */
unsigned short num_inputs;
unsigned short *inputs;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>element</i></dt> 
<dd>Returns the initialized element.</dd> 
<dt><i>num_inputs</i></dt> 
<dd>Specifies the number of inputs.</dd> 
<dt><i>inputs</i></dt> 
<dd>Specifies the list of inputs. Each entry in the list is an index of an element that will supply audio data to this element.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuMakeElementSum</b> sets the <i>type</i> member of <i>element</i> to <b>AuElementTypeSum</b> and initializes the <i>sum</i> member of <i>element</i> with the remaining arguments.</p>
<p><b>AuMakeElementSum</b> is implemented as a macro.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuMakeElementAddConstant</b>, <b>AuMakeElementBundle</b>, <b>AuMakeElementExportBucket</b>, <b>AuMakeElementExportClient</b>, <b>AuMakeElementExportDevice</b>, <b>AuMakeElementExportMonitor</b>, <b>AuMakeElementImportBucket</b>, <b>AuMakeElementImportClient</b>, <b>AuMakeElementImportDevice</b>, <b>AuMakeElementImportWaveForm</b>, <b>AuMakeElementMultiplyConstant</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
