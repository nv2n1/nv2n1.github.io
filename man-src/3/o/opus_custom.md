---
title: "opus_custom(3)"
name: "opus_custom"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_custom/"
description: "opus_custom – Opus Custom"
---

<p>opus_custom – Opus Custom</p>
<p> <br/> - Opus Custom is an optional part of the Opus specification and reference implementation which uses a distinct API from the regular API and supports frame sizes that are not normally supported. Use of Opus Custom is discouraged for all but very special applications for which a frame size different from 2.5, 5, 10, or 20 ms is needed (for either complexity or latency reasons) and where interoperability is less important.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct OpusCustomEncoder OpusCustomEncoder
Contains the state of an encoder. typedef struct OpusCustomDecoder OpusCustomDecoder
State of the decoder. typedef struct OpusCustomMode OpusCustomMode
The mode contains all the information necessary to create an encoder.</code></pre><h3>Functions</h3><p>OpusCustomMode * opus_custom_mode_create (opus_int32 Fs, int frame_size, int *error) Creates a new mode struct. void opus_custom_mode_destroy (OpusCustomMode *mode) Destroys a mode struct. int opus_custom_encoder_get_size (const OpusCustomMode *mode, int channels) Gets the size of an OpusCustomEncoder structure. OpusCustomEncoder * opus_custom_encoder_create (const OpusCustomMode *mode, int channels, int *error) Creates a new encoder state. void opus_custom_encoder_destroy (OpusCustomEncoder *st) Destroys an encoder state. int opus_custom_encode_float (OpusCustomEncoder *st, const float *pcm, int frame_size, unsigned char *compressed, int maxCompressedBytes) Encodes a frame of audio. int opus_custom_encode (OpusCustomEncoder *st, const opus_int16 *pcm, int frame_size, unsigned char *compressed, int maxCompressedBytes) Encodes a frame of audio. int opus_custom_encode24 (OpusCustomEncoder *st, const opus_int32 *pcm, int frame_size, unsigned char *compressed, int maxCompressedBytes) Encodes a frame of audio. int opus_custom_encoder_ctl (OpusCustomEncoder *OPUS_RESTRICT st, int request,...) Perform a CTL function on an Opus custom encoder. int opus_custom_decoder_get_size (const OpusCustomMode *mode, int channels) Gets the size of an OpusCustomDecoder structure. int opus_custom_decoder_init (OpusCustomDecoder *st, const OpusCustomMode *mode, int channels) Initializes a previously allocated decoder state The memory pointed to by st must be the size returned by opus_custom_decoder_get_size. OpusCustomDecoder * opus_custom_decoder_create (const OpusCustomMode *mode, int channels, int *error) Creates a new decoder state. void opus_custom_decoder_destroy (OpusCustomDecoder *st) Destroys a decoder state. int opus_custom_decode_float (OpusCustomDecoder *st, const unsigned char *data, int len, float *pcm, int frame_size) Decode an opus custom frame with floating point output. int opus_custom_decode (OpusCustomDecoder *st, const unsigned char *data, int len, opus_int16 *pcm, int frame_size) Decode an opus custom frame. int opus_custom_decode24 (OpusCustomDecoder *st, const unsigned char *data, int len, opus_int32 *pcm, int frame_size) Decode an opus custom frame. int opus_custom_decoder_ctl (OpusCustomDecoder *OPUS_RESTRICT st, int request,...) Perform a CTL function on an Opus custom decoder.</p><h2>Detailed Description</h2>
<p>Opus Custom is an optional part of the Opus specification and reference implementation which uses a distinct API from the regular API and supports frame sizes that are not normally supported. Use of Opus Custom is discouraged for all but very special applications for which a frame size different from 2.5, 5, 10, or 20 ms is needed (for either complexity or latency reasons) and where interoperability is less important.</p>
<p>In addition to the interoperability limitations the use of Opus custom disables a substantial chunk of the codec and generally lowers the quality available at a given bitrate. Normally when an application needs a different frame size from the codec it should buffer to match the sizes but this adds a small amount of delay which may be important in some very low latency applications. Some transports (especially constant rate RF transports) may also work best with frames of particular durations.</p>

<p>Libopus only supports custom modes if they are enabled at compile time.</p>

<p>The Opus Custom API is similar to the regular API but the <b>opus_encoder_create</b> and <b>opus_decoder_create</b> calls take an additional mode parameter which is a structure produced by a call to <b>opus_custom_mode_create</b>. Both the encoder and decoder must create a mode using the same sample rate (fs) and frame size (frame size) so these parameters must either be signaled out of band or fixed in a particular implementation.</p>

<p>Similar to regular Opus the custom modes support on the fly frame size switching, but the sizes available depend on the particular frame size in use. For some initial frame sizes on a single on the fly size is available.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>OpusCustomDecoder</b> <b>OpusCustomDecoder</b></h3>
<p>State of the decoder. One decoder state is needed for each stream. It is initialized once at the beginning of the stream. Do <i>not</i> re-initialize the state for every frame.</p>

<p>Decoder state</p> <h3>typedef struct <b>OpusCustomEncoder</b> <b>OpusCustomEncoder</b></h3>
<p>Contains the state of an encoder. One encoder state is needed for each stream. It is initialized once at the beginning of the stream. Do <i>not</i> re-initialize the state for every frame.</p>

<p>Encoder state</p> <h3>typedef struct <b>OpusCustomMode</b> <b>OpusCustomMode</b></h3>
<p>The mode contains all the information necessary to create an encoder. Both the encoder and decoder need to be initialized with exactly the same mode, otherwise the output will be corrupted. The mode MUST NOT BE DESTROYED until the encoders and decoders that use it are destroyed as well.</p>

<p>Mode configuration</p> <h2>Function Documentation</h2> <h3>int opus_custom_decode (<b>OpusCustomDecoder</b> * st, const unsigned char * data, int len, <b>opus_int16</b> * pcm, int frame_size)</h3>
<p>Decode an opus custom frame.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomDecoder*: Decoder state
<br/>
<i>data</i> char*: Input payload. Use a NULL pointer to indicate packet loss
<br/>
<i>len</i> int: Number of bytes in payload
<br/>
<i>pcm</i> opus_int16*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(<b>opus_int16</b>)
<br/>
<i>frame_size</i> Number of samples per channel of available space in *pcm.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3>int opus_custom_decode24 (<b>OpusCustomDecoder</b> * st, const unsigned char * data, int len, <b>opus_int32</b> * pcm, int frame_size)</h3>
<p>Decode an opus custom frame.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomDecoder*: Decoder state
<br/>
<i>data</i> char*: Input payload. Use a NULL pointer to indicate packet loss
<br/>
<i>len</i> int: Number of bytes in payload
<br/>
<i>pcm</i> opus_int32*: Output signal (interleaved if 2 channels) representing (or slightly exceeding) 24-bit values. length is frame_size*channels*sizeof(<b>opus_int32</b>)
<br/>
<i>frame_size</i> Number of samples per channel of available space in *pcm.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3>int opus_custom_decode_float (<b>OpusCustomDecoder</b> * st, const unsigned char * data, int len, float * pcm, int frame_size)</h3>
<p>Decode an opus custom frame with floating point output.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomDecoder*: Decoder state
<br/>
<i>data</i> char*: Input payload. Use a NULL pointer to indicate packet loss
<br/>
<i>len</i> int: Number of bytes in payload
<br/>
<i>pcm</i> float*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(float)
<br/>
<i>frame_size</i> Number of samples per channel of available space in *pcm.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3><b>OpusCustomDecoder</b> * opus_custom_decoder_create (const <b>OpusCustomMode</b> * mode, int channels, int * error)</h3>
<p>Creates a new decoder state. Each stream needs its own decoder state (can't be shared across simultaneous streams).</p>
<p><b>Parameters</b></p>
<p><i>mode</i> <b>OpusCustomMode</b><b>: Contains all the information about the characteristics of the stream (must be the same characteristics as used for the encoder)</b>
<br/>
<i>channels</i> int: Number of channels
<br/>
<i>error</i> int*: Returns an error code</p>
<p><b>Returns</b></p>
<p>Newly created decoder state.</p> <h3>int opus_custom_decoder_ctl (<b>OpusCustomDecoder</b> *OPUS_RESTRICT st, int request, ...)</h3>
<p>Perform a CTL function on an Opus custom decoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>See also</b></p>
<p><b>Generic CTLs</b></p> <h3>void opus_custom_decoder_destroy (<b>OpusCustomDecoder</b> * st)</h3>
<p>Destroys a decoder state.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomDecoder*: State to be freed.</p> <h3>int opus_custom_decoder_get_size (const <b>OpusCustomMode</b> * mode, int channels)</h3>
<p>Gets the size of an <b>OpusCustomDecoder</b> structure.</p>
<p><b>Parameters</b></p>
<p><i>mode</i> <b>OpusCustomMode</b> *<b>: Mode configuration</b>
<br/>
<i>channels</i> int: Number of channels</p>
<p><b>Returns</b></p>
<p>size</p> <h3>int opus_custom_decoder_init (<b>OpusCustomDecoder</b> * st, const <b>OpusCustomMode</b> * mode, int channels)</h3>
<p>Initializes a previously allocated decoder state The memory pointed to by st must be the size returned by opus_custom_decoder_get_size. This is intended for applications which use their own allocator instead of malloc.</p>
<p><b>See also</b></p>
<p><b>opus_custom_decoder_create()</b>,<b>opus_custom_decoder_get_size()</b> To reset a previously initialized state use the <b>OPUS_RESET_STATE</b> CTL.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomDecoder*: Decoder state
<br/>
<i>mode</i> <b>OpusCustomMode</b> *<b>: Contains all the information about the characteristics of the stream (must be the same characteristics as used for the encoder)</b>
<br/>
<i>channels</i> int: Number of channels</p>
<p><b>Returns</b></p>
<p>OPUS_OK Success or <b>Error codes</b></p> <h3>int opus_custom_encode (<b>OpusCustomEncoder</b> * st, const <b>opus_int16</b> * pcm, int frame_size, unsigned char * compressed, int maxCompressedBytes)</h3>
<p>Encodes a frame of audio.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomEncoder*: Encoder state
<br/>
<i>pcm</i> opus_int16*: PCM audio in signed 16-bit format (native endian). There must be exactly frame_size samples per channel.
<br/>
<i>frame_size</i> int: Number of samples per frame of input signal
<br/>
<i>compressed</i> char *: The compressed data is written here. This may not alias pcm and must be at least maxCompressedBytes long.
<br/>
<i>maxCompressedBytes</i> int: Maximum number of bytes to use for compressing the frame (can change from one frame to another)</p>
<p><b>Returns</b></p>
<p>Number of bytes written to &quot;compressed&quot;. If negative, an error has occurred (see error codes). It is IMPORTANT that the length returned be somehow transmitted to the decoder. Otherwise, no decoding is possible.</p> <h3>int opus_custom_encode24 (<b>OpusCustomEncoder</b> * st, const <b>opus_int32</b> * pcm, int frame_size, unsigned char * compressed, int maxCompressedBytes)</h3>
<p>Encodes a frame of audio.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomEncoder*: Encoder state
<br/>
<i>pcm</i> opus_int32*: PCM audio in signed 32-bit format (native endian) representing (or slightly exceeding) 24-bit values. There must be exactly frame_size samples per channel.
<br/>
<i>frame_size</i> int: Number of samples per frame of input signal
<br/>
<i>compressed</i> char *: The compressed data is written here. This may not alias pcm and must be at least maxCompressedBytes long.
<br/>
<i>maxCompressedBytes</i> int: Maximum number of bytes to use for compressing the frame (can change from one frame to another)</p>
<p><b>Returns</b></p>
<p>Number of bytes written to &quot;compressed&quot;. If negative, an error has occurred (see error codes). It is IMPORTANT that the length returned be somehow transmitted to the decoder. Otherwise, no decoding is possible.</p> <h3>int opus_custom_encode_float (<b>OpusCustomEncoder</b> * st, const float * pcm, int frame_size, unsigned char * compressed, int maxCompressedBytes)</h3>
<p>Encodes a frame of audio.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomEncoder*: Encoder state
<br/>
<i>pcm</i> float*: PCM audio in float format, with a normal range of +/-1.0. Samples with a range beyond +/-1.0 are supported but will be clipped by decoders using the integer API and should only be used if it is known that the far end supports extended dynamic range. There must be exactly frame_size samples per channel.
<br/>
<i>frame_size</i> int: Number of samples per frame of input signal
<br/>
<i>compressed</i> char *: The compressed data is written here. This may not alias pcm and must be at least maxCompressedBytes long.
<br/>
<i>maxCompressedBytes</i> int: Maximum number of bytes to use for compressing the frame (can change from one frame to another)</p>
<p><b>Returns</b></p>
<p>Number of bytes written to &quot;compressed&quot;. If negative, an error has occurred (see error codes). It is IMPORTANT that the length returned be somehow transmitted to the decoder. Otherwise, no decoding is possible.</p> <h3><b>OpusCustomEncoder</b> * opus_custom_encoder_create (const <b>OpusCustomMode</b> * mode, int channels, int * error)</h3>
<p>Creates a new encoder state. Each stream needs its own encoder state (can't be shared across simultaneous streams).</p>
<p><b>Parameters</b></p>
<p><i>mode</i> OpusCustomMode*: Contains all the information about the characteristics of the stream (must be the same characteristics as used for the decoder)
<br/>
<i>channels</i> int: Number of channels
<br/>
<i>error</i> int*: Returns an error code</p>
<p><b>Returns</b></p>
<p>Newly created encoder state.</p> <h3>int opus_custom_encoder_ctl (<b>OpusCustomEncoder</b> *OPUS_RESTRICT st, int request, ...)</h3>
<p>Perform a CTL function on an Opus custom encoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>See also</b></p>
<p><b>Encoder related CTLs</b></p> <h3>void opus_custom_encoder_destroy (<b>OpusCustomEncoder</b> * st)</h3>
<p>Destroys an encoder state.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusCustomEncoder*: State to be freed.</p> <h3>int opus_custom_encoder_get_size (const <b>OpusCustomMode</b> * mode, int channels)</h3>
<p>Gets the size of an <b>OpusCustomEncoder</b> structure.</p>
<p><b>Parameters</b></p>
<p><i>mode</i> <b>OpusCustomMode</b> *<b>: Mode configuration</b>
<br/>
<i>channels</i> int: Number of channels</p>
<p><b>Returns</b></p>
<p>size</p> <h3><b>OpusCustomMode</b> * opus_custom_mode_create (<b>opus_int32</b> Fs, int frame_size, int * error)</h3>
<p>Creates a new mode struct. This will be passed to an encoder or decoder. The mode MUST NOT BE DESTROYED until the encoders and decoders that use it are destroyed as well.</p>
<p><b>Parameters</b></p>
<p><i>Fs</i> int: Sampling rate (8000 to 96000 Hz)
<br/>
<i>frame_size</i> int: Number of samples (per channel) to encode in each packet (64 - 1024, prime factorization must contain zero or more 2s, 3s, or 5s and no other primes)
<br/>
<i>error</i> int*: Returned error code (if NULL, no error will be returned)</p>
<p><b>Returns</b></p>
<p>A newly created mode</p> <h3>void opus_custom_mode_destroy (<b>OpusCustomMode</b> * mode)</h3>
<p>Destroys a mode struct. Only call this after all encoders and decoders using this mode are destroyed as well.</p>
<p><b>Parameters</b></p>
<p><i>mode</i> OpusCustomMode*: Mode to be freed.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
