---
title: "AuConvertShortToData(3)"
name: "auconvertshorttodata"
section: "3"
letter: "a"
url: "/docs/linux/man/3-auconvertshorttodata/"
description: "AuConvertShortToData"
---

<h2><b>Name</b></h2>
<p><b>AuConvertShortToData</b> - convert signed short integers to the specified format.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;
int AuConvertShortToData(format, num_bytes, data)
int format;
int num_bytes;
AuPointer data;</code></pre><h2><b>Arguments</b></h2>
<dl> 
<dt><i>format</i></dt> 
<dd>Specifies the format to convert to. Currently, the following data formats are defined: <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b>, <b>AuFormatLinearSigned8</b>, <b>AuFormatLinearSigned16MSB</b>, <b>AuFormatLinearUnsigned16MSB</b>, <b>AuFormatSignedLinear16LSB</b>, and <b>AuFormatLinearUnsigned16LSB</b>.</dd> 
<dt><i>num_bytes</i></dt> 
<dd>Specifies the number of bytes of data.</dd> 
<dt><i>data</i></dt> 
<dd>Specifies the data to convert.</dd>
</dl> <h2><b>Description</b></h2>
<p><b>AuConvertShortToData</b> converts <i>num_bytes</i> of <i>data</i> from signed short integer to <i>format</i>, returning 0 if successful, or -1 if <i>format</i> isn't valid.</p> <h2><b>See</b> <b>Also</b></h2>
<p><b>AuConvertDataToShort</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
