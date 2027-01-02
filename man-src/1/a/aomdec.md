---
title: "aomdec(1)"
name: "aomdec"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aomdec/"
description: "aomdec – AOMedia Project AV1 Decoder"
---

<p>aomdec – AOMedia Project AV1 Decoder</p> <h2>SYNOPSIS</h2>
<pre><code>aomdec &lt;options&gt; filename</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>--help</b></dt> 
<dd>Show usage options and exit</dd> 
<dt><b>--codec=</b>&lt;arg&gt;</dt> 
<dd>Codec to use</dd> 
<dt><b>--yv12</b></dt> 
<dd>Output raw YV12 frames</dd> 
<dt><b>--i420</b></dt> 
<dd>Output raw I420 frames</dd> 
<dt><b>--flipuv</b></dt> 
<dd>Flip the chroma planes in the output</dd> 
<dt><b>--rawvideo</b></dt> 
<dd>Output raw YUV frames</dd> 
<dt><b>--noblit</b></dt> 
<dd>Don't process the decoded frames</dd> 
<dt><b>--progress</b></dt> 
<dd>Show progress after each frame decodes</dd> 
<dt><b>--limit=</b>&lt;arg&gt;</dt> 
<dd>Stop decoding after n frames</dd> 
<dt><b>--skip=</b>&lt;arg&gt;</dt> 
<dd>Skip the first n input frames</dd> 
<dt><b>--summary</b></dt> 
<dd>Show timing summary</dd> 
<dt><b>-o</b> &lt;arg&gt;, <b>--output=</b>&lt;arg&gt;</dt> 
<dd>Output file name pattern (see below)</dd> 
<dt><b>-t</b> &lt;arg&gt;, <b>--threads=</b>&lt;arg&gt;</dt> 
<dd>Max threads to use</dd> 
<dt><b>--row-mt=</b>&lt;arg&gt;</dt> 
<dd>Enable row based multi-threading, default: 0</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show version string</dd> 
<dt><b>-S</b>, <b>--scale</b></dt> 
<dd>Scale output frames uniformly</dd> 
<dt><b>--frame-buffers=</b>&lt;arg&gt;</dt> 
<dd>Number of frame buffers to use</dd> 
<dt><b>--md5</b></dt> 
<dd>Compute the MD5 sum of the decoded frame</dd> 
<dt><b>--framestats=</b>&lt;arg&gt;</dt> 
<dd>Output per-frame stats (.csv format)</dd> 
<dt><b>-k</b>, <b>--keep-going</b></dt> 
<dd>(debug) Continue decoding after error</dd> 
<dt><b>--output-bit-depth=</b>&lt;arg&gt;</dt> 
<dd>Output bit-depth for decoded frames</dd> 
<dt><b>--annexb</b></dt> 
<dd>Bitstream is in Annex-B format</dd> 
<dt><b>--oppoint=</b>&lt;arg&gt;</dt> 
<dd>Select an operating point of a scalable bitstream</dd> 
<dt><b>--all-layers</b></dt> 
<dd>Output all decoded frames of a scalable bitstream</dd> 
<dt><b>--skip-film-grain</b></dt> 
<dd>Skip film grain application</dd>
</dl>
<p>Output File Patterns:</p>
<dl> 
 
<dd>The <b>-o</b> argument specifies the name of the file(s) to write to. If the argument does not include any escape characters, the output will be written to a single file. Otherwise, the filename will be calculated by expanding the following escape characters:</dd>
</dl>
<dl> 
<dt>%w</dt> 
<dd>- Frame width</dd> 
<dt>%h</dt> 
<dd>- Frame height</dd>
<dd>%&lt;n&gt; - Frame number, zero padded to &lt;n&gt; places (1..9)</dd> 
 
<dd>Pattern arguments are only supported in conjunction with the <b>--yv12</b> and <b>--i420</b> options. If the <b>-o</b> option is not specified, the output will be directed to stdout.</dd></dl>
<p>Included decoders:</p>
<dl> 
<dt>av1</dt> 
<dd>- AOMedia Project AV1 Decoder v3.7.0</dd>
</dl>
