---
title: "opus_genericctls(3)"
name: "opus_genericctls"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_genericctls/"
description: "opus_genericctls – Generic CTLs"
---

<p>opus_genericctls – Generic CTLs</p>
<p> <br/> - These macros are used with the opus_decoder_ctl and opus_encoder_ctl calls to generate a particular request.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define OPUS_RESET_STATE
Resets the codec state to be equivalent to a freshly initialized state. #define OPUS_GET_FINAL_RANGE(x)
Gets the final state of the codec's entropy coder. #define OPUS_GET_BANDWIDTH(x)
Gets the encoder's configured bandpass or the decoder's last bandpass. #define OPUS_GET_SAMPLE_RATE(x)
Gets the sampling rate the encoder or decoder was initialized with. #define OPUS_SET_PHASE_INVERSION_DISABLED(x)
If set to 1, disables the use of phase inversion for intensity stereo, improving the quality of mono downmixes, but slightly reducing normal stereo quality. #define OPUS_GET_PHASE_INVERSION_DISABLED(x)
Gets the encoder's configured phase inversion status. #define OPUS_GET_IN_DTX(x)
Gets the DTX state of the encoder.</code></pre><h2>Detailed Description</h2>
<p>These macros are used with the opus_decoder_ctl and opus_encoder_ctl calls to generate a particular request.</p>
<p>When called on an <b>OpusDecoder</b><b> they apply to that particular decoder instance. When called on an </b><b>OpusEncoder</b><b> they apply to the corresponding setting on that encoder instance, if present.</b></p>

<p>Some usage examples:</p>

<pre>int ret;
opus_int32 pitch;
ret = opus_decoder_ctl(dec_ctx, OPUS_GET_PITCH(&amp;pitch));
if (ret == OPUS_OK) return ret;
opus_encoder_ctl(enc_ctx, OPUS_RESET_STATE);
opus_decoder_ctl(dec_ctx, OPUS_RESET_STATE);
opus_int32 enc_bw, dec_bw;
opus_encoder_ctl(enc_ctx, OPUS_GET_BANDWIDTH(&amp;enc_bw));
opus_decoder_ctl(dec_ctx, OPUS_GET_BANDWIDTH(&amp;dec_bw));
if (enc_bw != dec_bw) {
  printf(&quot;packet bandwidth mismatch!\n&quot;);
}</pre>
<p><b>See also</b></p>
<p><b>Opus Encoder</b>, <b>opus_decoder_ctl</b>, <b>opus_encoder_ctl</b>, <b>Decoder related CTLs</b>, <b>Encoder related CTLs</b></p> <h2>Macro Definition Documentation</h2> <h3>#define OPUS_GET_BANDWIDTH( x)</h3>
<p>Gets the encoder's configured bandpass or the decoder's last bandpass.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_BANDWIDTH</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b></b><b>OPUS_AUTO</b><b> </b></dt> 
 
 
<dd>(default)  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_NARROWBAND</b><b> </b></dt> 
 
 
<dd>4 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_MEDIUMBAND</b><b> </b></dt> 
 
 
<dd>6 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_WIDEBAND</b><b> </b></dt> 
 
 
<dd>8 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_SUPERWIDEBAND</b><b></b></dt> 
 
 
<dd>12 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_FULLBAND</b><b> </b></dt> 
 
 
<dd>20 kHz passband  </dd>
</dl> <h3>#define OPUS_GET_FINAL_RANGE( x)</h3>
<p>Gets the final state of the codec's entropy coder. This is used for testing purposes, The encoder and decoder state should be identical after coding a payload (assuming no data corruption or software bugs)</p>

<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_uint32</b> *<b>: Entropy coder state</b></p> <h3>#define OPUS_GET_IN_DTX( x)</h3>
<p>Gets the DTX state of the encoder. Returns whether the last encoded frame was either a comfort noise update during DTX or not encoded because of DTX.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>The encoder is not in DTX.  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>The encoder is in DTX.  </dd>
</dl> <h3>#define OPUS_GET_PHASE_INVERSION_DISABLED( x)</h3>
<p>Gets the encoder's configured phase inversion status.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_PHASE_INVERSION_DISABLED</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Stereo phase inversion enabled (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Stereo phase inversion disabled.  </dd>
</dl> <h3>#define OPUS_GET_SAMPLE_RATE( x)</h3>
<p>Gets the sampling rate the encoder or decoder was initialized with. This simply returns the Fs value passed to <b>opus_encoder_init()</b> or <b>opus_decoder_init()</b>.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Sampling rate of encoder or decoder.</b></p> <h3>#define OPUS_RESET_STATE</h3>
<p>Resets the codec state to be equivalent to a freshly initialized state. This should be called when switching streams in order to prevent the back to back decoding from giving different results from one at a time decoding.</p> <h3>#define OPUS_SET_PHASE_INVERSION_DISABLED( x)</h3>
<p>If set to 1, disables the use of phase inversion for intensity stereo, improving the quality of mono downmixes, but slightly reducing normal stereo quality. Disabling phase inversion in the decoder does not comply with RFC 6716, although it does not cause any interoperability issue and is expected to become part of the Opus standard once RFC 6716 is updated by draft-ietf-codec-opus-update.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_PHASE_INVERSION_DISABLED</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Enable phase inversion (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Disable phase inversion.  </dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
