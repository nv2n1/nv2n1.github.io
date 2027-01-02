---
title: "AuDataFormats(3)"
name: "audataformats"
section: "3"
letter: "a"
url: "/docs/linux/man/3-audataformats/"
description: "AuDataFormats"
---

<h2><b>Name</b></h2>
<p><b>AuDataFormats</b> - audio data formats.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>Currently, the following data formats are defined: AuFormatULAW8, AuFormatLinearUnsigned8, AuFormatLinearSigned8, AuFormatLinearSigned16MSB, AuFormatLinearUnsigned16MSB, AuFormatSignedLinear16LSB, and AuFormatLinearUnsigned16LSB.</p><dl> 
<dt><b>AuFormatULAW8</b></dt> 
<dd>Designates a data format in which samples are stored as 8-bit ulaw values.</dd> 
<dt><b>AuFormatLinearUnsigned8</b></dt> 
<dd>Designates a data format in which samples are stored as unsigned 8-bit values.</dd> 
<dt><b>AuFormatLinearSigned8</b></dt> 
<dd>Designates a data format in which samples are stored as signed 8-bit values.</dd> 
<dt><b>AuFormatLinearSigned16MSB</b></dt> 
<dd>Designates a data format in which samples are stored as signed 16-bit values, with the most significant byte first.</dd> 
<dt><b>AuFormatLinearUnsigned16MSB</b></dt> 
<dd>Designates a data format in which samples are stored as unsigned 16-bit values, with the most significant byte first.</dd> 
<dt><b>AuFormatSignedLinear16LSB</b></dt> 
<dd>Designates a data format which samples are stored as signed 16-bit values, with the least significant byte first.</dd> 
<dt><b>AuFormatLinearUnsigned16LSB</b></dt> 
<dd>Designates a data format which samples are stored as unsigned 16-bit values, with the least significant byte first.</dd>
</dl><h2><b>See</b> <b>Also</b></h2>
<p><b>AuFileFormats</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
