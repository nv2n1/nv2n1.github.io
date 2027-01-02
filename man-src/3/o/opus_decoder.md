---
title: "opus_decoder(3)"
name: "opus_decoder"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_decoder/"
description: "opus_decoder – Opus Decoder"
---

<p>opus_decoder – Opus Decoder</p>
<p> <br/> - This page describes the process and functions used to decode Opus.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct OpusDecoder OpusDecoder
Opus decoder state. typedef struct OpusDREDDecoder OpusDREDDecoder
Opus DRED decoder. typedef struct OpusDRED OpusDRED
Opus DRED state.</code></pre><h3>Functions</h3><p>int opus_decoder_get_size (int channels) Gets the size of an OpusDecoder structure. OpusDecoder * opus_decoder_create (opus_int32 Fs, int channels, int *error) Allocates and initializes a decoder state. int opus_decoder_init (OpusDecoder *st, opus_int32 Fs, int channels) Initializes a previously allocated decoder state. int opus_decode (OpusDecoder *st, const unsigned char *data, opus_int32 len, opus_int16 *pcm, int frame_size, int decode_fec) Decode an Opus packet. int opus_decode24 (OpusDecoder *st, const unsigned char *data, opus_int32 len, opus_int32 *pcm, int frame_size, int decode_fec) Decode an Opus packet. int opus_decode_float (OpusDecoder *st, const unsigned char *data, opus_int32 len, float *pcm, int frame_size, int decode_fec) Decode an Opus packet with floating point output. int opus_decoder_ctl (OpusDecoder *st, int request,...) Perform a CTL function on an Opus decoder. void opus_decoder_destroy (OpusDecoder *st) Frees an OpusDecoder allocated by opus_decoder_create(). int opus_dred_decoder_get_size (void) Gets the size of an OpusDREDDecoder structure. OpusDREDDecoder * opus_dred_decoder_create (int *error) Allocates and initializes an OpusDREDDecoder state. int opus_dred_decoder_init (OpusDREDDecoder *dec) Initializes an OpusDREDDecoder state. void opus_dred_decoder_destroy (OpusDREDDecoder *dec) Frees an OpusDREDDecoder allocated by opus_dred_decoder_create(). int opus_dred_decoder_ctl (OpusDREDDecoder *dred_dec, int request,...) Perform a CTL function on an Opus DRED decoder. int opus_dred_get_size (void) Gets the size of an OpusDRED structure. OpusDRED * opus_dred_alloc (int *error) Allocates and initializes a DRED state. void opus_dred_free (OpusDRED *dec) Frees an OpusDRED allocated by opus_dred_create(). int opus_dred_parse (OpusDREDDecoder *dred_dec, OpusDRED *dred, const unsigned char *data, opus_int32 len, opus_int32 max_dred_samples, opus_int32 sampling_rate, int *dred_end, int defer_processing) Decode an Opus DRED packet. int opus_dred_process (OpusDREDDecoder *dred_dec, const OpusDRED *src, OpusDRED *dst) Finish decoding an Opus DRED packet. int opus_decoder_dred_decode (OpusDecoder *st, const OpusDRED *dred, opus_int32 dred_offset, opus_int16 *pcm, opus_int32 frame_size) Decode audio from an Opus DRED packet with 16-bit output. int opus_decoder_dred_decode24 (OpusDecoder *st, const OpusDRED *dred, opus_int32 dred_offset, opus_int32 *pcm, opus_int32 frame_size) Decode audio from an Opus DRED packet with 24-bit output. int opus_decoder_dred_decode_float (OpusDecoder *st, const OpusDRED *dred, opus_int32 dred_offset, float *pcm, opus_int32 frame_size) Decode audio from an Opus DRED packet with floating point output. int opus_packet_parse (const unsigned char *data, opus_int32 len, unsigned char *out_toc, const unsigned char *frames[48], opus_int16 size[48], int *payload_offset) Parse an opus packet into one or more frames. int opus_packet_get_bandwidth (const unsigned char *data) Gets the bandwidth of an Opus packet. int opus_packet_get_samples_per_frame (const unsigned char *data, opus_int32 Fs) Gets the number of samples per frame from an Opus packet. int opus_packet_get_nb_channels (const unsigned char *data) Gets the number of channels from an Opus packet. int opus_packet_get_nb_frames (const unsigned char packet[], opus_int32 len) Gets the number of frames in an Opus packet. int opus_packet_get_nb_samples (const unsigned char packet[], opus_int32 len, opus_int32 Fs) Gets the number of samples of an Opus packet. int opus_packet_has_lbrr (const unsigned char packet[], opus_int32 len) Checks whether an Opus packet has LBRR. int opus_decoder_get_nb_samples (const OpusDecoder *dec, const unsigned char packet[], opus_int32 len) Gets the number of samples of an Opus packet. void opus_pcm_soft_clip (float *pcm, int frame_size, int channels, float *softclip_mem) Applies soft-clipping to bring a float signal within the [-1,1] range.</p><h2>Detailed Description</h2>
<p>This page describes the process and functions used to decode Opus.</p>
<p>The decoding process also starts with creating a decoder state. This can be done with:</p>

<pre>int          error;
OpusDecoder *dec;
dec = opus_decoder_create(Fs, channels, &amp;error);
</pre>
<p> <br/> where</p>
<ul> <li>Fs is the sampling rate and must be 8000, 12000, 16000, 24000, or 48000</li> <li>channels is the number of channels (1 or 2)</li> <li>error will hold the error code in case of failure (or <b>OPUS_OK</b> on success)</li> <li>the return value is a newly created decoder state to be used for decoding</li>
</ul>
<p>While <b>opus_decoder_create()</b> allocates memory for the state, it's also possible to initialize pre-allocated memory:</p>

<pre>int          size;
int          error;
OpusDecoder *dec;
size = opus_decoder_get_size(channels);
dec = malloc(size);
error = opus_decoder_init(dec, Fs, channels);
</pre>
<p> <br/> where <b>opus_decoder_get_size()</b> returns the required size for the decoder state. Note that future versions of this code may change the size, so no assumptions should be made about it.</p>

<p>The decoder state is always continuous in memory and only a shallow copy is sufficient to copy it (e.g. memcpy())</p>

<p>To decode a frame, <b>opus_decode()</b> or <b>opus_decode_float()</b> must be called with a packet of compressed audio data:</p>

<pre>frame_size = opus_decode(dec, packet, len, decoded, max_size, 0);
</pre>
<p> <br/> where</p>

<ul> <li>packet is the byte array containing the compressed data</li> <li>len is the exact number of bytes contained in the packet</li> <li>decoded is the decoded audio data in <b>opus_int16</b> (or float for <b>opus_decode_float()</b>)</li> <li>max_size is the max duration of the frame in samples (per channel) that can fit into the decoded_frame array</li>
</ul>
<p><b>opus_decode()</b> and <b>opus_decode_float()</b> return the number of samples (per channel) decoded from the packet. If that value is negative, then an error has occurred. This can occur if the packet is corrupted or if the audio buffer is too small to hold the decoded audio.</p>

<p>Opus is a stateful codec with overlapping blocks and as a result Opus packets are not coded independently of each other. Packets must be passed into the decoder serially and in the correct order for a correct decode. Lost packets can be replaced with loss concealment by calling the decoder with a null pointer and zero length for the missing packet.</p>

<p>A single codec state may only be accessed from a single thread at a time and any required locking must be performed by the caller. Separate streams must be decoded with separate decoder states and can be decoded in parallel unless the library was compiled with NONTHREADSAFE_PSEUDOSTACK defined.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>OpusDecoder</b> <b>OpusDecoder</b></h3>
<p>Opus decoder state. This contains the complete state of an Opus decoder. It is position independent and can be freely copied.</p>
<p><b>See also</b></p>
<p><b>opus_decoder_create</b>,<b>opus_decoder_init</b></p> <h3>typedef struct <b>OpusDRED</b> <b>OpusDRED</b></h3>
<p>Opus DRED state. This contains the complete state of an Opus DRED packet. It is position independent and can be freely copied.</p>
<p><b>See also</b></p>
<p>opus_dred_create,opus_dred_init</p> <h3>typedef struct <b>OpusDREDDecoder</b> <b>OpusDREDDecoder</b></h3>
<p>Opus DRED decoder. This contains the complete state of an Opus DRED decoder. It is position independent and can be freely copied.</p>
<p><b>See also</b></p>
<p><b>opus_dred_decoder_create</b>,<b>opus_dred_decoder_init</b></p> <h2>Function Documentation</h2> <h3>int opus_decode (<b>OpusDecoder</b> * st, const unsigned char * data, <b>opus_int32</b> len, <b>opus_int16</b> * pcm, int frame_size, int decode_fec)</h3>
<p>Decode an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state
<br/>
<i>data</i> char*: Input payload. Use a NULL pointer to indicate packet loss
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload*</b>
<br/>
<i>pcm</i> opus_int16*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(<b>opus_int16</b>)
<br/>
<i>frame_size</i> Number of samples per channel of available space in <i>pcm</i>. If this is less than the maximum packet duration (120ms; 5760 for 48kHz), this function will not be capable of decoding some packets. In the case of PLC (data==NULL) or FEC (decode_fec=1), then frame_size needs to be exactly the duration of audio that is missing, otherwise the decoder will not be in the optimal state to decode the next incoming packet. For the PLC and FEC cases, frame_size <b>must</b> be a multiple of 2.5 ms.
<br/>
<i>decode_fec</i> int: Flag (0 or 1) to request that any in-band forward error correction data be decoded. If no such data is available, the frame is decoded as if it were lost.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples per channel or <b>Error codes</b></p> <h3>int opus_decode24 (<b>OpusDecoder</b> * st, const unsigned char * data, <b>opus_int32</b> len, <b>opus_int32</b> * pcm, int frame_size, int decode_fec)</h3>
<p>Decode an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state
<br/>
<i>data</i> char*: Input payload. Use a NULL pointer to indicate packet loss
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload*</b>
<br/>
<i>pcm</i> opus_int32*: Output signal (interleaved if 2 channels) representing (or slightly exceeding) 24-bit values. length is frame_size*channels*sizeof(<b>opus_int32</b>)
<br/>
<i>frame_size</i> Number of samples per channel of available space in <i>pcm</i>. If this is less than the maximum packet duration (120ms; 5760 for 48kHz), this function will not be capable of decoding some packets. In the case of PLC (data==NULL) or FEC (decode_fec=1), then frame_size needs to be exactly the duration of audio that is missing, otherwise the decoder will not be in the optimal state to decode the next incoming packet. For the PLC and FEC cases, frame_size <b>must</b> be a multiple of 2.5 ms.
<br/>
<i>decode_fec</i> int: Flag (0 or 1) to request that any in-band forward error correction data be decoded. If no such data is available, the frame is decoded as if it were lost.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3>int opus_decode_float (<b>OpusDecoder</b> * st, const unsigned char * data, <b>opus_int32</b> len, float * pcm, int frame_size, int decode_fec)</h3>
<p>Decode an Opus packet with floating point output.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state
<br/>
<i>data</i> char*: Input payload. Use a NULL pointer to indicate packet loss
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload</b>
<br/>
<i>pcm</i> float*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(float)
<br/>
<i>frame_size</i> Number of samples per channel of available space in <i>pcm</i>. If this is less than the maximum packet duration (120ms; 5760 for 48kHz), this function will not be capable of decoding some packets. In the case of PLC (data==NULL) or FEC (decode_fec=1), then frame_size needs to be exactly the duration of audio that is missing, otherwise the decoder will not be in the optimal state to decode the next incoming packet. For the PLC and FEC cases, frame_size <b>must</b> be a multiple of 2.5 ms.
<br/>
<i>decode_fec</i> int: Flag (0 or 1) to request that any in-band forward error correction data be decoded. If no such data is available the frame is decoded as if it were lost.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples per channel or <b>Error codes</b></p> <h3><b>OpusDecoder</b> * opus_decoder_create (<b>opus_int32</b> Fs, int channels, int * error)</h3>
<p>Allocates and initializes a decoder state.</p>
<p><b>Parameters</b></p>
<p><i>Fs</i> <b>opus_int32</b><b>: Sample rate to decode at (Hz). This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels (1 or 2) to decode
<br/>
<i>error</i> int*: <b>OPUS_OK</b> Success or <b>Error codes</b></p>
<p>Internally Opus stores data at 48000 Hz, so that should be the default value for Fs. However, the decoder can efficiently decode to buffers at 8, 12, 16, and 24 kHz so if for some reason the caller cannot use data at the full sample rate, or knows the compressed data doesn't use the full frequency range, it can request decoding at a reduced rate. Likewise, the decoder is capable of filling in either mono or interleaved stereo pcm buffers, at the caller's request.</p> <h3>int opus_decoder_ctl (<b>OpusDecoder</b> * st, int request, ...)</h3>
<p>Perform a CTL function on an Opus decoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state.
<br/>
<i>request</i> This and all remaining parameters should be replaced by one of the convenience macros in <b>Generic CTLs</b> or <b>Decoder related CTLs</b>.</p>
<p><b>See also</b></p>
<p><b>Generic CTLs</b></p>
<p><b>Decoder related CTLs</b></p> <h3>void opus_decoder_destroy (<b>OpusDecoder</b> * st)</h3>
<p>Frees an <b>OpusDecoder</b><b> allocated by </b><b>opus_decoder_create()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: State to be freed.</p> <h3>int opus_decoder_dred_decode (<b>OpusDecoder</b> * st, const <b>OpusDRED</b> * dred, <b>opus_int32</b> dred_offset, <b>opus_int16</b> * pcm, <b>opus_int32</b> frame_size)</h3>
<p>Decode audio from an Opus DRED packet with 16-bit output.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state
<br/>
<i>dred</i> OpusDRED*: DRED state
<br/>
<i>dred_offset</i> <b>opus_int32</b><b>: position of the redundancy to decode (in samples before the beginning of the real audio data in the packet).</b>
<br/>
<i>pcm</i> opus_int16*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(<b>opus_int16</b>)
<br/>
<i>frame_size</i> Number of samples per channel to decode in <i>pcm</i>. frame_size <b>must</b> be a multiple of 2.5 ms.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3>int opus_decoder_dred_decode24 (<b>OpusDecoder</b> * st, const <b>OpusDRED</b> * dred, <b>opus_int32</b> dred_offset, <b>opus_int32</b> * pcm, <b>opus_int32</b> frame_size)</h3>
<p>Decode audio from an Opus DRED packet with 24-bit output.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state
<br/>
<i>dred</i> OpusDRED*: DRED state
<br/>
<i>dred_offset</i> <b>opus_int32</b><b>: position of the redundancy to decode (in samples before the beginning of the real audio data in the packet).</b>
<br/>
<i>pcm</i> opus_int32*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(<b>opus_int16</b>)
<br/>
<i>frame_size</i> Number of samples per channel to decode in <i>pcm</i>. frame_size <b>must</b> be a multiple of 2.5 ms.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3>int opus_decoder_dred_decode_float (<b>OpusDecoder</b> * st, const <b>OpusDRED</b> * dred, <b>opus_int32</b> dred_offset, float * pcm, <b>opus_int32</b> frame_size)</h3>
<p>Decode audio from an Opus DRED packet with floating point output.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state
<br/>
<i>dred</i> OpusDRED*: DRED state
<br/>
<i>dred_offset</i> <b>opus_int32</b><b>: position of the redundancy to decode (in samples before the beginning of the real audio data in the packet).</b>
<br/>
<i>pcm</i> float*: Output signal (interleaved if 2 channels). length is frame_size*channels*sizeof(float)
<br/>
<i>frame_size</i> Number of samples per channel to decode in <i>pcm</i>. frame_size <b>must</b> be a multiple of 2.5 ms.</p>
<p><b>Returns</b></p>
<p>Number of decoded samples or <b>Error codes</b></p> <h3>int opus_decoder_get_nb_samples (const <b>OpusDecoder</b> * dec, const unsigned char packet[], <b>opus_int32</b> len)</h3>
<p>Gets the number of samples of an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>dec</i> OpusDecoder*: Decoder state
<br/>
<i>packet</i> char*: Opus packet
<br/>
<i>len</i> <b>opus_int32</b><b>: Length of packet</b></p>
<p><b>Returns</b></p>
<p>Number of samples</p>
<p><b>Return values</b></p>
<p><i>OPUS_BAD_ARG</i> Insufficient data was passed to the function
<br/>
<i>OPUS_INVALID_PACKET</i> The compressed data passed is corrupted or of an unsupported type</p> <h3>int opus_decoder_get_size (int channels)</h3>
<p>Gets the size of an <b>OpusDecoder</b><b> structure.</b></p>
<p><b>Parameters</b></p>
<p><i>channels</i> int: Number of channels. This must be 1 or 2.</p>
<p><b>Returns</b></p>
<p>The size in bytes.</p> <h3>int opus_decoder_init (<b>OpusDecoder</b> * st, <b>opus_int32</b> Fs, int channels)</h3>
<p>Initializes a previously allocated decoder state. The state must be at least the size returned by <b>opus_decoder_get_size()</b>. This is intended for applications which use their own allocator instead of malloc.</p>
<p><b>See also</b></p>
<p><b>opus_decoder_create</b>,<b>opus_decoder_get_size</b> To reset a previously initialized state, use the <b>OPUS_RESET_STATE</b> CTL.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusDecoder*: Decoder state.
<br/>
<i>Fs</i> <b>opus_int32</b><b>: Sampling rate to decode to (Hz). This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels (1 or 2) to decode</p>
<p><b>Return values</b></p>
<p><i></i><b>OPUS_OK</b><i></i><b> Success or </b><b>Error codes</b><b></b></p> <h3><b>OpusDRED</b> * opus_dred_alloc (int * error)</h3>
<p>Allocates and initializes a DRED state.</p>
<p><b>Parameters</b></p>
<p><i>error</i> int*: <b>OPUS_OK</b> Success or <b>Error codes</b></p> <h3><b>OpusDREDDecoder</b> * opus_dred_decoder_create (int * error)</h3>
<p>Allocates and initializes an <b>OpusDREDDecoder</b> state.</p>
<p><b>Parameters</b></p>
<p><i>error</i> int*: <b>OPUS_OK</b> Success or <b>Error codes</b></p> <h3>int opus_dred_decoder_ctl (<b>OpusDREDDecoder</b> * dred_dec, int request, ...)</h3>
<p>Perform a CTL function on an Opus DRED decoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>Parameters</b></p>
<p><i>dred_dec</i> OpusDREDDecoder*: DRED Decoder state.
<br/>
<i>request</i> This and all remaining parameters should be replaced by one of the convenience macros in <b>Generic CTLs</b> or <b>Decoder related CTLs</b>.</p>
<p><b>See also</b></p>
<p><b>Generic CTLs</b></p>
<p><b>Decoder related CTLs</b></p> <h3>void opus_dred_decoder_destroy (<b>OpusDREDDecoder</b> * dec)</h3>
<p>Frees an <b>OpusDREDDecoder</b><b> allocated by </b><b>opus_dred_decoder_create()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>dec</i> OpusDREDDecoder*: State to be freed.</p> <h3>int opus_dred_decoder_get_size (void )</h3>
<p>Gets the size of an <b>OpusDREDDecoder</b><b> structure.</b></p>
<p><b>Returns</b></p>
<p>The size in bytes.</p> <h3>int opus_dred_decoder_init (<b>OpusDREDDecoder</b> * dec)</h3>
<p>Initializes an <b>OpusDREDDecoder</b><b> state.</b></p>
<p><b>Parameters</b></p>
<p><i>dec</i> OpusDREDDecoder*: State to be initialized.</p> <h3>void opus_dred_free (<b>OpusDRED</b> * dec)</h3>
<p>Frees an <b>OpusDRED</b><b> allocated by opus_dred_create().</b></p>
<p><b>Parameters</b></p>
<p><i>dec</i> OpusDRED*: State to be freed.</p> <h3>int opus_dred_get_size (void )</h3>
<p>Gets the size of an <b>OpusDRED</b><b> structure.</b></p>
<p><b>Returns</b></p>
<p>The size in bytes.</p> <h3>int opus_dred_parse (<b>OpusDREDDecoder</b> * dred_dec, <b>OpusDRED</b> * dred, const unsigned char * data, <b>opus_int32</b> len, <b>opus_int32</b> max_dred_samples, <b>opus_int32</b> sampling_rate, int * dred_end, int defer_processing)</h3>
<p>Decode an Opus DRED packet.</p>
<p><b>Parameters</b></p>
<p><i>dred_dec</i> OpusDRED*: DRED Decoder state
<br/>
<i>dred</i> OpusDRED*: DRED state
<br/>
<i>data</i> char*: Input payload
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload</b>
<br/>
<i>max_dred_samples</i> <b>opus_int32</b><b>: Maximum number of DRED samples that may be needed (if available in the packet).</b>
<br/>
<i>sampling_rate</i> <b>opus_int32</b><b>: Sampling rate used for max_dred_samples argument. Needs not match the actual sampling rate of the decoder.</b>
<br/>
<i>dred_end</i> opus_int32*: Number of non-encoded (silence) samples between the DRED timestamp and the last DRED sample.
<br/>
<i>defer_processing</i> int: Flag (0 or 1). If set to one, the CPU-intensive part of the DRED decoding is deferred until <b>opus_dred_process()</b> is called.</p>
<p><b>Returns</b></p>
<p>Offset (positive) of the first decoded DRED samples, zero if no DRED is present, or <b>Error codes</b></p> <h3>int opus_dred_process (<b>OpusDREDDecoder</b> * dred_dec, const <b>OpusDRED</b> * src, <b>OpusDRED</b> * dst)</h3>
<p>Finish decoding an Opus DRED packet. The function only needs to be called if <b>opus_dred_parse()</b> was called with defer_processing=1. The source and destination will often be the same DRED state.</p>
<p><b>Parameters</b></p>
<p><i>dred_dec</i> OpusDRED*: DRED Decoder state
<br/>
<i>src</i> OpusDRED*: Source DRED state to start the processing from.
<br/>
<i>dst</i> OpusDRED*: Destination DRED state to store the updated state after processing.</p>
<p><b>Returns</b></p>
<p><b>Error codes</b></p> <h3>int opus_packet_get_bandwidth (const unsigned char * data)</h3>
<p>Gets the bandwidth of an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>data</i> char*: Opus packet</p>
<p><b>Return values</b></p>
<p><i>OPUS_BANDWIDTH_NARROWBAND</i> Narrowband (4kHz bandpass)
<br/>
<i>OPUS_BANDWIDTH_MEDIUMBAND</i> Mediumband (6kHz bandpass)
<br/>
<i>OPUS_BANDWIDTH_WIDEBAND</i> Wideband (8kHz bandpass)
<br/>
<i>OPUS_BANDWIDTH_SUPERWIDEBAND</i> Superwideband (12kHz bandpass)
<br/>
<i>OPUS_BANDWIDTH_FULLBAND</i> Fullband (20kHz bandpass)
<br/>
<i>OPUS_INVALID_PACKET</i> The compressed data passed is corrupted or of an unsupported type</p> <h3>int opus_packet_get_nb_channels (const unsigned char * data)</h3>
<p>Gets the number of channels from an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>data</i> char*: Opus packet</p>
<p><b>Returns</b></p>
<p>Number of channels</p>
<p><b>Return values</b></p>
<p><i>OPUS_INVALID_PACKET</i> The compressed data passed is corrupted or of an unsupported type</p> <h3>int opus_packet_get_nb_frames (const unsigned char packet[], <b>opus_int32</b> len)</h3>
<p>Gets the number of frames in an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>packet</i> char*: Opus packet
<br/>
<i>len</i> <b>opus_int32</b><b>: Length of packet</b></p>
<p><b>Returns</b></p>
<p>Number of frames</p>
<p><b>Return values</b></p>
<p><i>OPUS_BAD_ARG</i> Insufficient data was passed to the function
<br/>
<i>OPUS_INVALID_PACKET</i> The compressed data passed is corrupted or of an unsupported type</p> <h3>int opus_packet_get_nb_samples (const unsigned char packet[], <b>opus_int32</b> len, <b>opus_int32</b> Fs)</h3>
<p>Gets the number of samples of an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>packet</i> char*: Opus packet
<br/>
<i>len</i> <b>opus_int32</b><b>: Length of packet</b>
<br/>
<i>Fs</i> <b>opus_int32</b><b>: Sampling rate in Hz. This must be a multiple of 400, or inaccurate results will be returned.</b></p>
<p><b>Returns</b></p>
<p>Number of samples</p>
<p><b>Return values</b></p>
<p><i>OPUS_BAD_ARG</i> Insufficient data was passed to the function
<br/>
<i>OPUS_INVALID_PACKET</i> The compressed data passed is corrupted or of an unsupported type</p> <h3>int opus_packet_get_samples_per_frame (const unsigned char * data, <b>opus_int32</b> Fs)</h3>
<p>Gets the number of samples per frame from an Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>data</i> char*: Opus packet. This must contain at least one byte of data.
<br/>
<i>Fs</i> <b>opus_int32</b><b>: Sampling rate in Hz. This must be a multiple of 400, or inaccurate results will be returned.</b></p>
<p><b>Returns</b></p>
<p>Number of samples per frame.</p> <h3>int opus_packet_has_lbrr (const unsigned char packet[], <b>opus_int32</b> len)</h3>
<p>Checks whether an Opus packet has LBRR.</p>
<p><b>Parameters</b></p>
<p><i>packet</i> char*: Opus packet
<br/>
<i>len</i> <b>opus_int32</b><b>: Length of packet</b></p>
<p><b>Returns</b></p>
<p>1 is LBRR is present, 0 otherwise</p>
<p><b>Return values</b></p>
<p><i>OPUS_INVALID_PACKET</i> The compressed data passed is corrupted or of an unsupported type</p> <h3>int opus_packet_parse (const unsigned char * data, <b>opus_int32</b> len, unsigned char * out_toc, const unsigned char * frames[48], <b>opus_int16</b> size[48], int * payload_offset)</h3>
<p>Parse an opus packet into one or more frames. Opus_decode will perform this operation internally so most applications do not need to use this function. This function does not copy the frames, the returned pointers are pointers into the input packet.</p>
<p><b>Parameters</b></p>
<p><i>data</i> char*: Opus packet to be parsed
<br/>
<i>len</i> <b>opus_int32</b><b>: size of data</b>
<br/>
<i>out_toc</i> char*: TOC pointer
<br/>
<i>frames</i> char*[48] encapsulated frames
<br/>
<i>size</i> <b>opus_int16</b>[48]<b> sizes of the encapsulated frames</b>
<br/>
<i>payload_offset</i> int*: returns the position of the payload within the packet (in bytes)</p>
<p><b>Returns</b></p>
<p>number of frames</p> <h3>void opus_pcm_soft_clip (float * pcm, int frame_size, int channels, float * softclip_mem)</h3>
<p>Applies soft-clipping to bring a float signal within the [-1,1] range. If the signal is already in that range, nothing is done. If there are values outside of [-1,1], then the signal is clipped as smoothly as possible to both fit in the range and avoid creating excessive distortion in the process.</p>
<p><b>Parameters</b></p>
<p><i>pcm</i> float*: Input PCM and modified PCM
<br/>
<i>frame_size</i> int Number of samples per channel to process
<br/>
<i>channels</i> int: Number of channels
<br/>
<i>softclip_mem</i> float*: State memory for the soft clipping process (one float per channel, initialized to zero)</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
