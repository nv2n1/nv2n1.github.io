---
title: "vpxdec(1)"
name: "vpxdec"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vpxdec/"
description: "vpxdec – VP8 and VP9 video decoding encoding tool"
---

<p>vpxdec – VP8 and VP9 video decoding encoding tool</p> <h2>SYNOPSIS</h2>
<pre><code>vpxdec &lt;options&gt; -o dst_filename src_filename</code></pre><h2>OPTIONS</h2>
<dl> 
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
<dt><b>--postproc</b></dt> 
<dd>Postprocess decoded frames</dd> 
<dt><b>--summary</b></dt> 
<dd>Show timing summary</dd> 
<dt><b>-o</b> &lt;arg&gt;, <b>--output=</b>&lt;arg&gt;</dt> 
<dd>Output file name pattern (see below)</dd> 
<dt><b>-t</b> &lt;arg&gt;, <b>--threads=</b>&lt;arg&gt;</dt> 
<dd>Max threads to use</dd> 
<dt><b>--frame-parallel</b></dt> 
<dd>Frame parallel decode</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Show version string</dd> 
<dt><b>-S</b>, <b>--scale</b></dt> 
<dd>Scale output frames uniformly</dd> 
<dt><b>--frame-buffers=</b>&lt;arg&gt;</dt> 
<dd>Number of frame buffers to use</dd> 
<dt><b>--md5</b></dt> 
<dd>Compute the MD5 sum of the decoded frame</dd> 
<dt><b>--error-concealment</b></dt> 
<dd>Enable decoder error-concealment</dd> 
<dt><b>-k</b>, <b>--keep-going</b></dt> 
<dd>(debug) Continue decoding after error</dd>
</dl> <h3>VP8 Postprocessing Options:</h3>
<dl> 
<dt><b>--noise-level=</b>&lt;arg&gt;</dt> 
<dd>Enable VP8 postproc add noise</dd> 
<dt><b>--deblock</b></dt> 
<dd>Enable VP8 deblocking</dd> 
<dt><b>--demacroblock-level=</b>&lt;arg&gt;</dt> 
<dd>Enable VP8 demacroblocking, w/ level</dd> 
<dt><b>--pp-debug-info=</b>&lt;arg&gt;</dt> 
<dd>Enable VP8 visible debug info</dd> 
<dt><b>--pp-dbg-ref-frame=</b>&lt;arg&gt;</dt> 
<dd>Display only selected reference frame per macro block</dd> 
<dt><b>--pp-dbg-mb-modes=</b>&lt;arg&gt;</dt> 
<dd>Display only selected macro block modes</dd> 
<dt><b>--pp-dbg-b-modes=</b>&lt;arg&gt;</dt> 
<dd>Display only selected block modes</dd> 
<dt><b>--pp-dbg-mvs=</b>&lt;arg&gt;</dt> 
<dd>Draw only selected motion vectors</dd> 
<dt><b>--mfqe</b></dt> 
<dd>Enable multiframe quality enhancement</dd>
</dl> <h3>Output File Patterns:</h3>
<dl> 
 
<dd>The <b>-o</b> argument specifies the name of the file(s) to write to. If the argument does not include any escape characters, the output will be written to a single file. Otherwise, the filename will be calculated by expanding the following escape characters:</dd>
</dl>
<dl> 
<dt>%w</dt> 
<dd>- Frame width</dd> 
<dt>%h</dt> 
<dd>- Frame height</dd>
<dd>%&lt;n&gt; - Frame number, zero padded to &lt;n&gt; places (1..9)</dd> 
 
<dd>Pattern arguments are only supported in conjunction with the <b>--yv12</b> and <b>--i420</b> options. If the <b>-o</b> option is not specified, the output will be directed to stdout.</dd></dl> <h3>Included decoders:</h3>
<dl> 
<dt>vp8</dt> 
<dd>- WebM Project VP8 Decoder v1.6.0</dd> 
<dt>vp9</dt> 
<dd>- WebM Project VP9 Decoder v1.6.0</dd>
</dl>
