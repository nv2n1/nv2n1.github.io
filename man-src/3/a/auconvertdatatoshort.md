---
title: "AuConvertDataToShort(3)"
name: "auconvertdatatoshort"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auconvertdatatoshort/"
description: "AuConvertDataToShort"
---

<h2><b>Name</b></h2>
<p><b>AuConvertDataToShort</b> - convert audio data from the specified format to signed short integer.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int AuConvertDataToShort(format, num_bytes, data)
int format;
int num_bytes;
AuPointer data;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>format</i></dt> 
<dd>Specifies the format of the data. Currently, the following data formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes of data.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the data to convert.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuConvertDataToShort</b> converts <i>num_bytes</i> of <i>data</i> from <i>format</i> to signed short integer, returning 0 if successful, or -1 if <i>format</i> isn't valid.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuConvertShortToData</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
