---
title: "opus_encoderctls(3)"
name: "opus_encoderctls"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_encoderctls/"
description: "opus_encoderctls – Encoder related CTLs"
---

<p>opus_encoderctls – Encoder related CTLs</p>
<p> <br/> - These are convenience macros for use with the opus_encode_ctl interface.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define OPUS_SET_COMPLEXITY(x)
Configures the encoder's computational complexity. #define OPUS_GET_COMPLEXITY(x)
Gets the encoder's complexity configuration. #define OPUS_SET_BITRATE(x)
Configures the bitrate in the encoder. #define OPUS_GET_BITRATE(x)
Gets the encoder's bitrate configuration. #define OPUS_SET_VBR(x)
Enables or disables variable bitrate (VBR) in the encoder. #define OPUS_GET_VBR(x)
Determine if variable bitrate (VBR) is enabled in the encoder. #define OPUS_SET_VBR_CONSTRAINT(x)
Enables or disables constrained VBR in the encoder. #define OPUS_GET_VBR_CONSTRAINT(x)
Determine if constrained VBR is enabled in the encoder. #define OPUS_SET_FORCE_CHANNELS(x)
Configures mono/stereo forcing in the encoder. #define OPUS_GET_FORCE_CHANNELS(x)
Gets the encoder's forced channel configuration. #define OPUS_SET_MAX_BANDWIDTH(x)
Configures the maximum bandpass that the encoder will select automatically. #define OPUS_GET_MAX_BANDWIDTH(x)
Gets the encoder's configured maximum allowed bandpass. #define OPUS_SET_BANDWIDTH(x)
Sets the encoder's bandpass to a specific value. #define OPUS_SET_SIGNAL(x)
Configures the type of signal being encoded. #define OPUS_GET_SIGNAL(x)
Gets the encoder's configured signal type. #define OPUS_SET_APPLICATION(x)
Configures the encoder's intended application. #define OPUS_GET_APPLICATION(x)
Gets the encoder's configured application. #define OPUS_GET_LOOKAHEAD(x)
Gets the total samples of delay added by the entire codec. #define OPUS_SET_INBAND_FEC(x)
Configures the encoder's use of inband forward error correction (FEC). #define OPUS_GET_INBAND_FEC(x)
Gets encoder's configured use of inband forward error correction. #define OPUS_SET_PACKET_LOSS_PERC(x)
Configures the encoder's expected packet loss percentage. #define OPUS_GET_PACKET_LOSS_PERC(x)
Gets the encoder's configured packet loss percentage. #define OPUS_SET_DTX(x)
Configures the encoder's use of discontinuous transmission (DTX). #define OPUS_GET_DTX(x)
Gets encoder's configured use of discontinuous transmission. #define OPUS_SET_LSB_DEPTH(x)
Configures the depth of signal being encoded. #define OPUS_GET_LSB_DEPTH(x)
Gets the encoder's configured signal depth. #define OPUS_SET_EXPERT_FRAME_DURATION(x)
Configures the encoder's use of variable duration frames. #define OPUS_GET_EXPERT_FRAME_DURATION(x)
Gets the encoder's configured use of variable duration frames. #define OPUS_SET_PREDICTION_DISABLED(x)
If set to 1, disables almost all use of prediction, making frames almost completely independent. #define OPUS_GET_PREDICTION_DISABLED(x)
Gets the encoder's configured prediction status. #define OPUS_SET_DRED_DURATION(x)
If non-zero, enables Deep Redundancy (DRED) and use the specified maximum number of 10-ms redundant frames. #define OPUS_GET_DRED_DURATION(x)
Gets the encoder's configured Deep Redundancy (DRED) maximum number of frames. #define OPUS_SET_DNN_BLOB(data, len)
Provide external DNN weights from binary object (only when explicitly built without the weights). #define OPUS_SET_QEXT(x)
If set to 1, enables quality extension (QEXT), otherwise disables it (default). #define OPUS_GET_QEXT(x)
Gets the encoder's configured quality extension (QEXT).</code></pre><h2>Detailed Description</h2>
<p>These are convenience macros for use with the opus_encode_ctl interface.</p>
<p>They are used to generate the appropriate series of arguments for that call, passing the correct type, size and so on as expected for each particular request.</p>

<p>Some usage examples:</p>

<pre>int ret;
ret = opus_encoder_ctl(enc_ctx, OPUS_SET_BANDWIDTH(OPUS_AUTO));
if (ret != OPUS_OK) return ret;
opus_int32 rate;
opus_encoder_ctl(enc_ctx, OPUS_GET_BANDWIDTH(&amp;rate));
opus_encoder_ctl(enc_ctx, OPUS_RESET_STATE);</pre>
<p><b>See also</b></p>
<p><b>Generic CTLs</b>, <b>Opus Encoder</b></p> <h2>Macro Definition Documentation</h2> <h3>#define OPUS_GET_APPLICATION( x)</h3>
<p>Gets the encoder's configured application.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_APPLICATION</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b></b><b>OPUS_APPLICATION_VOIP</b><b> </b></dt> 
 
 
<dd>Process signal for improved speech intelligibility.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_AUDIO</b><b> </b></dt> 
 
 
<dd>Favor faithfulness to the original input.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_RESTRICTED_LOWDELAY</b><b> </b></dt> 
 
 
<dd>Configure the minimum possible coding delay by disabling certain modes of operation.  </dd>
</dl> <h3>#define OPUS_GET_BITRATE( x)</h3>
<p>Gets the encoder's bitrate configuration.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_BITRATE</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns the bitrate in bits per second. The default is determined based on the number of channels and the input sampling rate.</b></p> <h3>#define OPUS_GET_COMPLEXITY( x)</h3>
<p>Gets the encoder's complexity configuration.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_COMPLEXITY</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns a value in the range 0-10, inclusive.</b></p> <h3>#define OPUS_GET_DRED_DURATION( x)</h3>
<p>Gets the encoder's configured Deep Redundancy (DRED) maximum number of frames.</p> <h3>#define OPUS_GET_DTX( x)</h3>
<p>Gets encoder's configured use of discontinuous transmission.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_DTX</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>DTX disabled (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>DTX enabled.  </dd>
</dl> <h3>#define OPUS_GET_EXPERT_FRAME_DURATION( x)</h3>
<p>Gets the encoder's configured use of variable duration frames.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_EXPERT_FRAME_DURATION</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>OPUS_FRAMESIZE_ARG</b></dt> 
 
 
<dd>Select frame size from the argument (default).  </dd> 
<dt><b>OPUS_FRAMESIZE_2_5_MS</b></dt> 
 
 
<dd>Use 2.5 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_5_MS</b></dt> 
 
 
<dd>Use 5 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_10_MS</b></dt> 
 
 
<dd>Use 10 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_20_MS</b></dt> 
 
 
<dd>Use 20 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_40_MS</b></dt> 
 
 
<dd>Use 40 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_60_MS</b></dt> 
 
 
<dd>Use 60 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_80_MS</b></dt> 
 
 
<dd>Use 80 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_100_MS</b></dt> 
 
 
<dd>Use 100 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_120_MS</b></dt> 
 
 
<dd>Use 120 ms frames.  </dd>
</dl> <h3>#define OPUS_GET_FORCE_CHANNELS( x)</h3>
<p>Gets the encoder's forced channel configuration.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_FORCE_CHANNELS</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>:</b></p>
<dl> 
<dt><b></b><b>OPUS_AUTO</b><b></b></dt> 
 
 
<dd>Not forced (default)  </dd> 
<dt><b>1 </b></dt> 
 
 
<dd>Forced mono  </dd> 
<dt><b>2 </b></dt> 
 
 
<dd>Forced stereo  </dd>
</dl> <h3>#define OPUS_GET_INBAND_FEC( x)</h3>
<p>Gets encoder's configured use of inband forward error correction.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_INBAND_FEC</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Inband FEC disabled (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Inband FEC enabled. If the packet loss rate is sufficiently high, Opus will automatically switch to SILK even at high rates to enable use of that FEC.  </dd> 
<dt><b>2</b></dt> 
 
 
<dd>Inband FEC enabled, but does not necessarily switch to SILK if we have music.  </dd>
</dl> <h3>#define OPUS_GET_LOOKAHEAD( x)</h3>
<p>Gets the total samples of delay added by the entire codec. This can be queried by the encoder and then the provided number of samples can be skipped on from the start of the decoder's output to provide time aligned input and output. From the perspective of a decoding application the real data begins this many samples late.</p>

<p>The decoder contribution to this delay is identical for all decoders, but the encoder portion of the delay may vary from implementation to implementation, version to version, or even depend on the encoder's initial configuration. Applications needing delay compensation should call this CTL rather than hard-coding a value.</p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Number of lookahead samples</b></p> <h3>#define OPUS_GET_LSB_DEPTH( x)</h3>
<p>Gets the encoder's configured signal depth.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_LSB_DEPTH</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Input precision in bits, between 8 and 24 (default: 24).</b></p> <h3>#define OPUS_GET_MAX_BANDWIDTH( x)</h3>
<p>Gets the encoder's configured maximum allowed bandpass.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_MAX_BANDWIDTH</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Allowed values:</b></p>
<dl> 
<dt><b></b><b>OPUS_BANDWIDTH_NARROWBAND</b><b> </b></dt> 
 
 
<dd>4 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_MEDIUMBAND</b><b> </b></dt> 
 
 
<dd>6 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_WIDEBAND</b><b> </b></dt> 
 
 
<dd>8 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_SUPERWIDEBAND</b><b></b></dt> 
 
 
<dd>12 kHz passband  </dd> 
<dt><b></b><b>OPUS_BANDWIDTH_FULLBAND</b><b> </b></dt> 
 
 
<dd>20 kHz passband (default)  </dd>
</dl> <h3>#define OPUS_GET_PACKET_LOSS_PERC( x)</h3>
<p>Gets the encoder's configured packet loss percentage.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_PACKET_LOSS_PERC</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns the configured loss percentage in the range 0-100, inclusive (default: 0).</b></p> <h3>#define OPUS_GET_PREDICTION_DISABLED( x)</h3>
<p>Gets the encoder's configured prediction status.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_PREDICTION_DISABLED</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Prediction enabled (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Prediction disabled.  </dd>
</dl> <h3>#define OPUS_GET_QEXT( x)</h3>
<p>Gets the encoder's configured quality extension (QEXT).</p> <h3>#define OPUS_GET_SIGNAL( x)</h3>
<p>Gets the encoder's configured signal type.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_SIGNAL</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b></b><b>OPUS_AUTO</b><b> </b></dt> 
 
 
<dd>(default)  </dd> 
<dt><b></b><b>OPUS_SIGNAL_VOICE</b><b></b></dt> 
 
 
<dd>Bias thresholds towards choosing LPC or Hybrid modes.  </dd> 
<dt><b></b><b>OPUS_SIGNAL_MUSIC</b><b></b></dt> 
 
 
<dd>Bias thresholds towards choosing MDCT modes.  </dd>
</dl> <h3>#define OPUS_GET_VBR( x)</h3>
<p>Determine if variable bitrate (VBR) is enabled in the encoder.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_VBR</b></p>
<p><b>OPUS_GET_VBR_CONSTRAINT</b></p> <p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Hard CBR.  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>VBR (default). The exact type of VBR may be retrieved via <b>OPUS_GET_VBR_CONSTRAINT</b>.  </dd>
</dl> <h3>#define OPUS_GET_VBR_CONSTRAINT( x)</h3>
<p>Determine if constrained VBR is enabled in the encoder.</p>
<p><b>See also</b></p>
<p><b>OPUS_SET_VBR_CONSTRAINT</b></p>
<p><b>OPUS_GET_VBR</b></p> <p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b> *<b>: Returns one of the following values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Unconstrained VBR.  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Constrained VBR (default).  </dd>
</dl> <h3>#define OPUS_SET_APPLICATION( x)</h3>
<p>Configures the encoder's intended application. The initial value is a mandatory argument to the encoder_create function.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_APPLICATION</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Returns one of the following values:</b></p>
<dl> 
<dt><b></b><b>OPUS_APPLICATION_VOIP</b><b> </b></dt> 
 
 
<dd>Process signal for improved speech intelligibility.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_AUDIO</b><b> </b></dt> 
 
 
<dd>Favor faithfulness to the original input.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_RESTRICTED_LOWDELAY</b><b> </b></dt> 
 
 
<dd>Configure the minimum possible coding delay by disabling certain modes of operation.  </dd>
</dl> <h3>#define OPUS_SET_BANDWIDTH( x)</h3>
<p>Sets the encoder's bandpass to a specific value. This prevents the encoder from automatically selecting the bandpass based on the available bitrate. If an application knows the bandpass of the input audio it is providing, it should normally use <b>OPUS_SET_MAX_BANDWIDTH</b> instead, which still gives the encoder the freedom to reduce the bandpass when the bitrate becomes too low, for better overall quality.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_BANDWIDTH</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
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
</dl> <h3>#define OPUS_SET_BITRATE( x)</h3>
<p>Configures the bitrate in the encoder. Rates from 500 to 512000 bits per second are meaningful, as well as the special values <b>OPUS_AUTO</b> and <b>OPUS_BITRATE_MAX</b>. The value <b>OPUS_BITRATE_MAX</b> can be used to cause the codec to use as much rate as it can, which is useful for controlling the rate by adjusting the output buffer size.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_BITRATE</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Bitrate in bits per second. The default is determined based on the number of channels and the input sampling rate.</b></p> <h3>#define OPUS_SET_COMPLEXITY( x)</h3>
<p>Configures the encoder's computational complexity. The supported range is 0-10 inclusive with 10 representing the highest complexity.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_COMPLEXITY</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values: 0-10, inclusive.</b></p> <h3>#define OPUS_SET_DNN_BLOB( data, len)</h3>
<p>Provide external DNN weights from binary object (only when explicitly built without the weights).</p> <h3>#define OPUS_SET_DRED_DURATION( x)</h3>
<p>If non-zero, enables Deep Redundancy (DRED) and use the specified maximum number of 10-ms redundant frames.</p> <h3>#define OPUS_SET_DTX( x)</h3>
<p>Configures the encoder's use of discontinuous transmission (DTX).</p>
<p><b>Note</b></p>
<p>This is only applicable to the LPC layer</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_DTX</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Disable DTX (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Enabled DTX.  </dd>
</dl> <h3>#define OPUS_SET_EXPERT_FRAME_DURATION( x)</h3>
<p>Configures the encoder's use of variable duration frames. When variable duration is enabled, the encoder is free to use a shorter frame size than the one requested in the opus_encode*() call. It is then the user's responsibility to verify how much audio was encoded by checking the ToC byte of the encoded packet. The part of the audio that was not encoded needs to be resent to the encoder for the next call. Do not use this option unless you <b>really</b> know what you are doing.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_EXPERT_FRAME_DURATION</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>OPUS_FRAMESIZE_ARG</b></dt> 
 
 
<dd>Select frame size from the argument (default).  </dd> 
<dt><b>OPUS_FRAMESIZE_2_5_MS</b></dt> 
 
 
<dd>Use 2.5 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_5_MS</b></dt> 
 
 
<dd>Use 5 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_10_MS</b></dt> 
 
 
<dd>Use 10 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_20_MS</b></dt> 
 
 
<dd>Use 20 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_40_MS</b></dt> 
 
 
<dd>Use 40 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_60_MS</b></dt> 
 
 
<dd>Use 60 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_80_MS</b></dt> 
 
 
<dd>Use 80 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_100_MS</b></dt> 
 
 
<dd>Use 100 ms frames.  </dd> 
<dt><b>OPUS_FRAMESIZE_120_MS</b></dt> 
 
 
<dd>Use 120 ms frames.  </dd>
</dl> <h3>#define OPUS_SET_FORCE_CHANNELS( x)</h3>
<p>Configures mono/stereo forcing in the encoder. This can force the encoder to produce packets encoded as either mono or stereo, regardless of the format of the input audio. This is useful when the caller knows that the input signal is currently a mono source embedded in a stereo stream.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_FORCE_CHANNELS</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b></b><b>OPUS_AUTO</b><b></b></dt> 
 
 
<dd>Not forced (default)  </dd> 
<dt><b>1 </b></dt> 
 
 
<dd>Forced mono  </dd> 
<dt><b>2 </b></dt> 
 
 
<dd>Forced stereo  </dd>
</dl> <h3>#define OPUS_SET_INBAND_FEC( x)</h3>
<p>Configures the encoder's use of inband forward error correction (FEC).</p>
<p><b>Note</b></p>
<p>This is only applicable to the LPC layer</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_INBAND_FEC</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Disable inband FEC (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Inband FEC enabled. If the packet loss rate is sufficiently high, Opus will automatically switch to SILK even at high rates to enable use of that FEC.  </dd> 
<dt><b>2</b></dt> 
 
 
<dd>Inband FEC enabled, but does not necessarily switch to SILK if we have music.  </dd>
</dl> <h3>#define OPUS_SET_LSB_DEPTH( x)</h3>
<p>Configures the depth of signal being encoded. This is a hint which helps the encoder identify silence and near-silence. It represents the number of significant bits of linear intensity below which the signal contains ignorable quantization or other noise.</p>

<p>For example, <b>OPUS_SET_LSB_DEPTH(14)</b> would be an appropriate setting for G.711 u-law input. <b>OPUS_SET_LSB_DEPTH(16)</b> would be appropriate for 16-bit linear pcm input with <b>opus_encode_float()</b>.</p>

<p>When using <b>opus_encode()</b> instead of <b>opus_encode_float()</b>, or when libopus is compiled for fixed-point, the encoder uses the minimum of the value set here and the value 16.</p>

<p><b>See also</b></p>
<p><b>OPUS_GET_LSB_DEPTH</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Input precision in bits, between 8 and 24 (default: 24).</b></p> <h3>#define OPUS_SET_MAX_BANDWIDTH( x)</h3>
<p>Configures the maximum bandpass that the encoder will select automatically. Applications should normally use this instead of <b>OPUS_SET_BANDWIDTH</b> (leaving that set to the default, <b>OPUS_AUTO</b>). This allows the application to set an upper bound based on the type of input it is providing, but still gives the encoder the freedom to reduce the bandpass when the bitrate becomes too low, for better overall quality.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_MAX_BANDWIDTH</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>OPUS_BANDWIDTH_NARROWBAND </b></dt> 
 
 
<dd>4 kHz passband  </dd> 
<dt><b>OPUS_BANDWIDTH_MEDIUMBAND </b></dt> 
 
 
<dd>6 kHz passband  </dd> 
<dt><b>OPUS_BANDWIDTH_WIDEBAND </b></dt> 
 
 
<dd>8 kHz passband  </dd> 
<dt><b>OPUS_BANDWIDTH_SUPERWIDEBAND</b></dt> 
 
 
<dd>12 kHz passband  </dd> 
<dt><b>OPUS_BANDWIDTH_FULLBAND </b></dt> 
 
 
<dd>20 kHz passband (default)  </dd>
</dl> <h3>#define OPUS_SET_PACKET_LOSS_PERC( x)</h3>
<p>Configures the encoder's expected packet loss percentage. Higher values trigger progressively more loss resistant behavior in the encoder at the expense of quality at a given bitrate in the absence of packet loss, but greater quality under loss.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_PACKET_LOSS_PERC</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Loss percentage in the range 0-100, inclusive (default: 0).</b></p> <h3>#define OPUS_SET_PREDICTION_DISABLED( x)</h3>
<p>If set to 1, disables almost all use of prediction, making frames almost completely independent. This reduces quality.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_PREDICTION_DISABLED</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Enable prediction (default).  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Disable prediction.  </dd>
</dl> <h3>#define OPUS_SET_QEXT( x)</h3>
<p>If set to 1, enables quality extension (QEXT), otherwise disables it (default). Warning: This will <i>hurt</i> audio quality unless operating at a very high bitrate.</p> <h3>#define OPUS_SET_SIGNAL( x)</h3>
<p>Configures the type of signal being encoded. This is a hint which helps the encoder's mode selection.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_SIGNAL</b></p>
<p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b></b><b>OPUS_AUTO</b><b> </b></dt> 
 
 
<dd>(default)  </dd> 
<dt><b></b><b>OPUS_SIGNAL_VOICE</b><b></b></dt> 
 
 
<dd>Bias thresholds towards choosing LPC or Hybrid modes.  </dd> 
<dt><b></b><b>OPUS_SIGNAL_MUSIC</b><b></b></dt> 
 
 
<dd>Bias thresholds towards choosing MDCT modes.  </dd>
</dl> <h3>#define OPUS_SET_VBR( x)</h3>
<p>Enables or disables variable bitrate (VBR) in the encoder. The configured bitrate may not be met exactly because frames must be an integer number of bytes in length.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_VBR</b></p>
<p><b>OPUS_SET_VBR_CONSTRAINT</b></p> <p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Hard CBR. For LPC/hybrid modes at very low bit-rate, this can cause noticeable quality degradation.  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>VBR (default). The exact type of VBR is controlled by <b>OPUS_SET_VBR_CONSTRAINT</b>.  </dd>
</dl> <h3>#define OPUS_SET_VBR_CONSTRAINT( x)</h3>
<p>Enables or disables constrained VBR in the encoder. This setting is ignored when the encoder is in CBR mode.</p>
<p><b>Warning</b></p>
<p>Only the MDCT mode of Opus currently heeds the constraint. Speech mode ignores it completely, hybrid mode may fail to obey it if the LPC layer uses more bitrate than the constraint would have permitted.</p>
<p><b>See also</b></p>
<p><b>OPUS_GET_VBR_CONSTRAINT</b></p>
<p><b>OPUS_SET_VBR</b></p> <p><b>Parameters</b></p>
<p><i>x</i> <b>opus_int32</b><b>: Allowed values:</b></p>
<dl> 
<dt><b>0</b></dt> 
 
 
<dd>Unconstrained VBR.  </dd> 
<dt><b>1</b></dt> 
 
 
<dd>Constrained VBR (default). This creates a maximum of one frame of buffering delay assuming a transport with a serialization speed of the nominal bitrate.  </dd>
</dl> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
