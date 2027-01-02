---
title: "opus_encoder(3)"
name: "opus_encoder"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_encoder/"
description: "opus_encoder – Opus Encoder"
---

<p>opus_encoder – Opus Encoder</p>
<p> <br/> - This page describes the process and functions used to encode Opus.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct OpusEncoder OpusEncoder
Opus encoder state.</code></pre><h3>Functions</h3><p>int opus_encoder_get_size (int channels) Gets the size of an OpusEncoder structure. OpusEncoder * opus_encoder_create (opus_int32 Fs, int channels, int application, int *error) Allocates and initializes an encoder state. int opus_encoder_init (OpusEncoder *st, opus_int32 Fs, int channels, int application) Initializes a previously allocated encoder state The memory pointed to by st must be at least the size returned by opus_encoder_get_size(). opus_int32 opus_encode (OpusEncoder *st, const opus_int16 *pcm, int frame_size, unsigned char *data, opus_int32 max_data_bytes) Encodes an Opus frame. opus_int32 opus_encode24 (OpusEncoder *st, const opus_int32 *pcm, int frame_size, unsigned char *data, opus_int32 max_data_bytes) Encodes an Opus frame. opus_int32 opus_encode_float (OpusEncoder *st, const float *pcm, int frame_size, unsigned char *data, opus_int32 max_data_bytes) Encodes an Opus frame from floating point input. void opus_encoder_destroy (OpusEncoder *st) Frees an OpusEncoder allocated by opus_encoder_create(). int opus_encoder_ctl (OpusEncoder *st, int request,...) Perform a CTL function on an Opus encoder.</p><h2>Detailed Description</h2>
<p>This page describes the process and functions used to encode Opus.</p>
<p>Since Opus is a stateful codec, the encoding process starts with creating an encoder state. This can be done with:</p>

<pre>int          error;
OpusEncoder *enc;
enc = opus_encoder_create(Fs, channels, application, &amp;error);</pre>
<p>From this point, enc can be used for encoding an audio stream. An encoder state <b>must</b> <b>not</b> be used for more than one stream at the same time. Similarly, the encoder state <b>must</b> <b>not</b> be re-initialized for each frame.</p>

<p>While <b>opus_encoder_create()</b> allocates memory for the state, it's also possible to initialize pre-allocated memory:</p>

<pre>int          size;
int          error;
OpusEncoder *enc;
size = opus_encoder_get_size(channels);
enc = malloc(size);
error = opus_encoder_init(enc, Fs, channels, application);</pre>
<p>where <b>opus_encoder_get_size()</b> returns the required size for the encoder state. Note that future versions of this code may change the size, so no assumptions should be made about it.</p>

<p>The encoder state is always continuous in memory and only a shallow copy is sufficient to copy it (e.g. memcpy())</p>

<p>It is possible to change some of the encoder's settings using the <b>opus_encoder_ctl()</b> interface. All these settings already default to the recommended value, so they should only be changed when necessary. The most common settings one may want to change are:</p>

<pre>opus_encoder_ctl(enc, OPUS_SET_BITRATE(bitrate));
opus_encoder_ctl(enc, OPUS_SET_COMPLEXITY(complexity));
opus_encoder_ctl(enc, OPUS_SET_SIGNAL(signal_type));</pre>
<p>where</p>

<ul> <li>bitrate is in bits per second (b/s)</li> <li>complexity is a value from 1 to 10, where 1 is the lowest complexity and 10 is the highest</li> <li>signal_type is either OPUS_AUTO (default), OPUS_SIGNAL_VOICE, or OPUS_SIGNAL_MUSIC</li>
</ul>
<p>See <b>Encoder related CTLs</b> and <b>Generic CTLs</b> for a complete list of parameters that can be set or queried. Most parameters can be set or changed at any time during a stream.</p>

<p>To encode a frame, <b>opus_encode()</b> or <b>opus_encode_float()</b> must be called with exactly one frame (2.5, 5, 10, 20, 40 or 60 ms) of audio data:</p>

<pre>len = opus_encode(enc, audio_frame, frame_size, packet, max_packet);
</pre>
<p>where</p>
<ul> <li>audio_frame is the audio data in <b>opus_int16</b> (or float for <b>opus_encode_float()</b>)</li> <li>frame_size is the duration of the frame in samples (per channel)</li> <li>packet is the byte array to which the compressed data is written</li> <li>max_packet is the maximum number of bytes that can be written in the packet (4000 bytes is recommended). Do not use max_packet to control VBR target bitrate, instead use the <b>OPUS_SET_BITRATE</b> CTL.</li>
</ul>
<p><b>opus_encode()</b> and <b>opus_encode_float()</b> return the number of bytes actually written to the packet. The return value <b>can be negative</b>, which indicates that an error has occurred. If the return value is 2 bytes or less, then the packet does not need to be transmitted (DTX).</p>

<p>Once the encoder state if no longer needed, it can be destroyed with</p>

<pre>opus_encoder_destroy(enc);</pre>
<p>If the encoder was created with <b>opus_encoder_init()</b> rather than <b>opus_encoder_create()</b>, then no action is required aside from potentially freeing the memory that was manually allocated for it (calling free(enc) for the example above)</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>OpusEncoder</b> <b>OpusEncoder</b></h3>
<p>Opus encoder state. This contains the complete state of an Opus encoder. It is position independent and can be freely copied.</p>
<p><b>See also</b></p>
<p><b>opus_encoder_create</b>,<b>opus_encoder_init</b></p> <h2>Function Documentation</h2> <h3><b>opus_int32</b> opus_encode (<b>OpusEncoder</b> * st, const <b>opus_int16</b> * pcm, int frame_size, unsigned char * data, <b>opus_int32</b> max_data_bytes)</h3>
<p>Encodes an Opus frame.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusEncoder*: Encoder state
<br/>
<i>pcm</i> opus_int16*: Input signal (interleaved if 2 channels). length is frame_size*channels*sizeof(<b>opus_int16</b>)
<br/>
<i>frame_size</i> int: Number of samples per channel in the input signal. This must be an Opus frame size for the encoder's sampling rate. For example, at 48 kHz the permitted values are 120, 240, 480, 960, 1920, and 2880. Passing in a duration of less than 10 ms (480 samples at 48 kHz) will prevent the encoder from using the LPC or hybrid modes.
<br/>
<i>data</i> unsigned char*: Output payload. This must contain storage for at least <i>max_data_bytes</i>.
<br/>
<i>max_data_bytes</i> <b>opus_int32</b><b>: Size of the allocated memory for the output payload. This may be used to impose an upper limit on the instant bitrate, but should not be used as the only bitrate control. Use </b><b>OPUS_SET_BITRATE</b><b> to control the bitrate.</b></p>
<p><b>Returns</b></p>
<p>The length of the encoded packet (in bytes) on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3><b>opus_int32</b> opus_encode24 (<b>OpusEncoder</b> * st, const <b>opus_int32</b> * pcm, int frame_size, unsigned char * data, <b>opus_int32</b> max_data_bytes)</h3>
<p>Encodes an Opus frame.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusEncoder*: Encoder state
<br/>
<i>pcm</i> opus_int32*: Input signal (interleaved if 2 channels) representing (or slightly exceeding) 24-bit values. length is frame_size*channels*sizeof(<b>opus_int32</b>)
<br/>
<i>frame_size</i> int: Number of samples per channel in the input signal. This must be an Opus frame size for the encoder's sampling rate. For example, at 48 kHz the permitted values are 120, 240, 480, 960, 1920, and 2880. Passing in a duration of less than 10 ms (480 samples at 48 kHz) will prevent the encoder from using the LPC or hybrid modes.
<br/>
<i>data</i> unsigned char*: Output payload. This must contain storage for at least <i>max_data_bytes</i>.
<br/>
<i>max_data_bytes</i> <b>opus_int32</b><b>: Size of the allocated memory for the output payload. This may be used to impose an upper limit on the instant bitrate, but should not be used as the only bitrate control. Use </b><b>OPUS_SET_BITRATE</b><b> to control the bitrate.</b></p>
<p><b>Returns</b></p>
<p>The length of the encoded packet (in bytes) on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3><b>opus_int32</b> opus_encode_float (<b>OpusEncoder</b> * st, const float * pcm, int frame_size, unsigned char * data, <b>opus_int32</b> max_data_bytes)</h3>
<p>Encodes an Opus frame from floating point input.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusEncoder*: Encoder state
<br/>
<i>pcm</i> float*: Input in float format (interleaved if 2 channels), with a normal range of +/-1.0. Samples with a range beyond +/-1.0 are supported but will be clipped by decoders using the integer API and should only be used if it is known that the far end supports extended dynamic range. length is frame_size*channels*sizeof(float)
<br/>
<i>frame_size</i> int: Number of samples per channel in the input signal. This must be an Opus frame size for the encoder's sampling rate. For example, at 48 kHz the permitted values are 120, 240, 480, 960, 1920, and 2880. Passing in a duration of less than 10 ms (480 samples at 48 kHz) will prevent the encoder from using the LPC or hybrid modes.
<br/>
<i>data</i> unsigned char*: Output payload. This must contain storage for at least <i>max_data_bytes</i>.
<br/>
<i>max_data_bytes</i> <b>opus_int32</b><b>: Size of the allocated memory for the output payload. This may be used to impose an upper limit on the instant bitrate, but should not be used as the only bitrate control. Use </b><b>OPUS_SET_BITRATE</b><b> to control the bitrate.</b></p>
<p><b>Returns</b></p>
<p>The length of the encoded packet (in bytes) on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3><b>OpusEncoder</b> * opus_encoder_create (<b>opus_int32</b> Fs, int channels, int application, int * error)</h3>
<p>Allocates and initializes an encoder state. There are three coding modes:</p>

<p><b>OPUS_APPLICATION_VOIP</b> gives best quality at a given bitrate for voice signals. It enhances the input signal by high-pass filtering and emphasizing formants and harmonics. Optionally it includes in-band forward error correction to protect against packet loss. Use this mode for typical VoIP applications. Because of the enhancement, even at high bitrates the output may sound different from the input.</p>

<p><b>OPUS_APPLICATION_AUDIO</b> gives best quality at a given bitrate for most non-voice signals like music. Use this mode for music and mixed (music/voice) content, broadcast, and applications requiring less than 15 ms of coding delay.</p>

<p><b>OPUS_APPLICATION_RESTRICTED_LOWDELAY</b> configures low-delay mode that disables the speech-optimized mode in exchange for slightly reduced delay. This mode can only be set on an newly initialized or freshly reset encoder because it changes the codec delay.</p>

<p>This is useful when the caller knows that the speech-optimized modes will not be needed (use with caution).</p>
<p><b>Parameters</b></p>
<p><i>Fs</i> <b>opus_int32</b><b>: Sampling rate of input signal (Hz) This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels (1 or 2) in input signal
<br/>
<i>application</i> int: Coding mode (one of <b>OPUS_APPLICATION_VOIP</b>, <b>OPUS_APPLICATION_AUDIO</b>, or <b>OPUS_APPLICATION_RESTRICTED_LOWDELAY</b>)
<br/>
<i>error</i> int*: <b>Error codes</b></p>
<p><b>Note</b></p>
<p>Regardless of the sampling rate and number channels selected, the Opus encoder can switch to a lower audio bandwidth or number of channels if the bitrate selected is too low. This also means that it is safe to always use 48 kHz stereo input and let the encoder optimize the encoding.</p> <h3>int opus_encoder_ctl (<b>OpusEncoder</b> * st, int request, ...)</h3>
<p>Perform a CTL function on an Opus encoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusEncoder*: Encoder state.
<br/>
<i>request</i> This and all remaining parameters should be replaced by one of the convenience macros in <b>Generic CTLs</b> or <b>Encoder related CTLs</b>.</p>
<p><b>See also</b></p>
<p><b>Generic CTLs</b></p>
<p><b>Encoder related CTLs</b></p> <h3>void opus_encoder_destroy (<b>OpusEncoder</b> * st)</h3>
<p>Frees an <b>OpusEncoder</b><b> allocated by </b><b>opus_encoder_create()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusEncoder*: State to be freed.</p> <h3>int opus_encoder_get_size (int channels)</h3>
<p>Gets the size of an <b>OpusEncoder</b><b> structure.</b></p>
<p><b>Parameters</b></p>
<p><i>channels</i> int: Number of channels. This must be 1 or 2.</p>
<p><b>Returns</b></p>
<p>The size in bytes.</p>
<p><b>Note</b></p>
<p>Since this function does not take the application as input, it will overestimate the size required for OPUS_APPLICATION_RESTRICTED_SILK and OPUS_APPLICATION_RESTRICTED_CELT. That is generally not a problem, except when trying to know the size to use for a copy.</p> <h3>int opus_encoder_init (<b>OpusEncoder</b> * st, <b>opus_int32</b> Fs, int channels, int application)</h3>
<p>Initializes a previously allocated encoder state The memory pointed to by st must be at least the size returned by <b>opus_encoder_get_size()</b>. This is intended for applications which use their own allocator instead of malloc.</p>
<p><b>See also</b></p>
<p><b>opus_encoder_create()</b>,<b>opus_encoder_get_size()</b> To reset a previously initialized state, use the <b>OPUS_RESET_STATE</b> CTL.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusEncoder*: Encoder state
<br/>
<i>Fs</i> <b>opus_int32</b><b>: Sampling rate of input signal (Hz) This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels (1 or 2) in input signal
<br/>
<i>application</i> int: Coding mode (one of OPUS_APPLICATION_VOIP, OPUS_APPLICATION_AUDIO, or OPUS_APPLICATION_RESTRICTED_LOWDELAY)</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_OK</b><i></i><b> Success or </b><b>Error codes</b><b></b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
