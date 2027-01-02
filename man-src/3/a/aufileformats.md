---
title: "AuFileFormats(3)"
name: "aufileformats"
section: "3"
letter: "a"
url: "/docs/linux/man/3-aufileformats/"
description: "AuFileFormats"
---

<h2><b>Name</b></h2>
<p><b>AuFileFormats</b> - audio file formats.</p> <h2><b>Synopsis</b></h2>
<pre><code>#include &lt;audio/audiolib.h&gt;</code></pre><p>Currently, the following file formats are supported: SoundFileFormatSnd, SoundFileFormatVoc, SoundFileFormatWave, SoundFileFormatAiff, SoundFileFormatSvx.</p><dl> 
<dt><b>SoundFileFormatSnd</b></dt> 
<dd>Designates the format used by Sun and NeXT machines. Supports the <b>AuFormatULAW8</b>, <b>AuFormatLinearUnsigned8</b> and <b>AuFormatLinearSigned16MSB</b> data formats.</dd> 
<dt><b>SoundFileFormatVoc</b></dt> 
<dd>Designates the Creative Labs VOC file format. Supports the <b>AuFormatLinearUnsigned8</b> data format.</dd> 
<dt><b>SoundFileFormatWave</b></dt> 
<dd>Designates the Microsoft WAVE file format. Supports the <b>AuFormatLinearUnsigned8</b> and <b>AuFormatLinearSigned16LSB</b> data formats.</dd> 
<dt><b>SoundFileFormatAiff</b></dt> 
<dd>Designates the format used by Apple and SGI machines. Supports the <b>AuFormatLinearSigned8</b> and <b>AuFormatLinearSigned16MSB</b> data formats.</dd> 
<dt><b>SoundFileFormatSvx</b></dt> 
<dd>Designates the format used on Amigas. Supports the <b>AuFormatLinearSigned8</b> data format.</dd>
</dl><h2><b>See</b> <b>Also</b></h2>
<p><b>AuDataFormats</b>.</p>
<p>audiolib - <b>Network Audio System</b> C Language Interface</p>
