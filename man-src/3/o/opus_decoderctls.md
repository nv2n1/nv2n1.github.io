---
title: "opus_decoderctls(3)"
name: "opus_decoderctls"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_decoderctls/"
description: "opus_decoderctls – Decoder related CTLs"
---

<p>opus_decoderctls – Decoder related CTLs</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define OPUS_SET_GAIN(x)
Configures decoder gain adjustment. #define OPUS_GET_GAIN(x)
Gets the decoder's configured gain adjustment. #define OPUS_GET_LAST_PACKET_DURATION(x)
Gets the duration (in samples) of the last packet successfully decoded or concealed. #define OPUS_GET_PITCH(x)
Gets the pitch of the last decoded frame, if available. #define OPUS_SET_OSCE_BWE(x)
Enables blind bandwidth extension for wideband signals if decoding sampling rate is 48 kHz. #define OPUS_GET_OSCE_BWE(x)
Gets blind bandwidth extension flag for wideband signals if decoding sampling rate is 48 kHz. #define OPUS_SET_IGNORE_EXTENSIONS(x)
If set to 1, the decoder will ignore all extensions found in the padding area (does not affect DRED, which is decoded separately). #define OPUS_GET_IGNORE_EXTENSIONS(x)
Gets whether the decoder is ignoring extensions.</code></pre><h2>Detailed Description</h2>
<p><b>See also</b></p>
<p><b>Generic CTLs</b>, <b>Encoder related CTLs</b>, <b>Opus Decoder</b></p> <h2>Macro Definition Documentation</h2> <h3>#define OPUS_GET_GAIN( x)</h3>
<p>Gets the decoder's configured gain adjustment.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_GAIN</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Amount to scale PCM signal by in Q8 dB units.</b></p> <h3>#define OPUS_GET_IGNORE_EXTENSIONS( x)</h3>
<p>Gets whether the decoder is ignoring extensions.</p> <h3>#define OPUS_GET_LAST_PACKET_DURATION( x)</h3>
<p>Gets the duration (in samples) of the last packet successfully decoded or concealed.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Number of samples (at current sampling rate).</b></p> <h3>#define OPUS_GET_OSCE_BWE( x)</h3>
<p>Gets blind bandwidth extension flag for wideband signals if decoding sampling rate is 48 kHz.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: 1 if bwe enabled, 0 if disabled.</b></p> <h3>#define OPUS_GET_PITCH( x)</h3>
<p>Gets the pitch of the last decoded frame, if available. This can be used for any post-processing algorithm requiring the use of pitch, e.g. time stretching/shortening. If the last frame was not voiced, or if the pitch was not coded in the frame, then zero is returned.</p>

<p>This CTL is only implemented for decoder instances.</p>

<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: pitch period at 48 kHz (or 0 if not available)</b></p> <h3>#define OPUS_SET_GAIN( x)</h3>
<p>Configures decoder gain adjustment. Scales the decoded output by a factor specified in Q8 dB units. This has a maximum range of -32768 to 32767 inclusive, and returns OPUS_BAD_ARG otherwise. The default is zero indicating no adjustment. This setting survives decoder reset.</p>

<p>gain = pow(10, x/(20.0*256))</p>

<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Amount to scale PCM signal by in Q8 dB units.</b></p> <h3>#define OPUS_SET_IGNORE_EXTENSIONS( x)</h3>
<p>If set to 1, the decoder will ignore all extensions found in the padding area (does not affect DRED, which is decoded separately).</p> <h3>#define OPUS_SET_OSCE_BWE( x)</h3>
<p>Enables blind bandwidth extension for wideband signals if decoding sampling rate is 48 kHz.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> <b>: 1 enables bandwidth extension, 0 disables it. The default is 0.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
