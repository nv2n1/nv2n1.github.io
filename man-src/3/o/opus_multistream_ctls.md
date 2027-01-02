---
title: "opus_multistream_ctls(3)"
name: "opus_multistream_ctls"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_multistream_ctls/"
description: "opus_multistream_ctls – Multistream specific encoder and decoder CTLs"
---

<p>opus_multistream_ctls – Multistream specific encoder and decoder CTLs</p>
<p> <br/> - These are convenience macros that are specific to the <b>opus_multistream_encoder_ctl()</b> and <b>opus_multistream_decoder_ctl()</b> interface.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define OPUS_MULTISTREAM_GET_ENCODER_STATE(x, y)
Gets the encoder state for an individual stream of a multistream encoder. #define OPUS_MULTISTREAM_GET_DECODER_STATE(x, y)
Gets the decoder state for an individual stream of a multistream decoder.</code></pre><h2>Detailed Description</h2>
<p>These are convenience macros that are specific to the <b>opus_multistream_encoder_ctl()</b> and <b>opus_multistream_decoder_ctl()</b> interface.</p>
<p>The CTLs from <b>Generic CTLs</b>, <b>Encoder related CTLs</b>, and <b>Decoder related CTLs</b> may be applied to a multistream encoder or decoder as well. In addition, you may retrieve the encoder or decoder state for an specific stream via <b>OPUS_MULTISTREAM_GET_ENCODER_STATE</b> or <b>OPUS_MULTISTREAM_GET_DECODER_STATE</b> and apply CTLs to it individually.</p> <h2>Macro Definition Documentation</h2> <h3>#define OPUS_MULTISTREAM_GET_DECODER_STATE( x, y)</h3>
<p>Gets the decoder state for an individual stream of a multistream decoder.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: The index of the stream whose decoder you wish to retrieve. This must be non-negative and less than the </b>streams<b> parameter used to initialize the decoder.</b>
<br/>
<i>y</i> OpusDecoder**: Returns a pointer to the given decoder state.</p>
<p><b>Return values</b></p>
<p><i>OPUS_BAD_ARG</i> The index of the requested stream was out of range.</p> <h3>#define OPUS_MULTISTREAM_GET_ENCODER_STATE( x, y)</h3>
<p>Gets the encoder state for an individual stream of a multistream encoder.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: The index of the stream whose encoder you wish to retrieve. This must be non-negative and less than the </b>streams<b> parameter used to initialize the encoder.</b>
<br/>
<i>y</i> OpusEncoder**: Returns a pointer to the given encoder state.</p>
<p><b>Return values</b></p>
<p><i>OPUS_BAD_ARG</i> The index of the requested stream was out of range.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
