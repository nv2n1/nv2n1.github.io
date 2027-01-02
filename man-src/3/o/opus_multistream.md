---
title: "opus_multistream(3)"
name: "opus_multistream"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_multistream/"
description: "opus_multistream – Opus Multistream API"
---

<p>opus_multistream – Opus Multistream API</p>
<p> <br/> - The multistream API allows individual Opus streams to be combined into a single packet, enabling support for up to 255 channels.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct OpusMSEncoder OpusMSEncoder
Opus multistream encoder state. typedef struct OpusMSDecoder OpusMSDecoder
Opus multistream decoder state.</code></pre><h3>Multistream encoder functions</h3><p>opus_int32 opus_multistream_encoder_get_size (int streams, int coupled_streams) Gets the size of an OpusMSEncoder structure. opus_int32 opus_multistream_surround_encoder_get_size (int channels, int mapping_family) OpusMSEncoder * opus_multistream_encoder_create (opus_int32 Fs, int channels, int streams, int coupled_streams, const unsigned char *mapping, int application, int *error) Allocates and initializes a multistream encoder state. OpusMSEncoder * opus_multistream_surround_encoder_create (opus_int32 Fs, int channels, int mapping_family, int *streams, int *coupled_streams, unsigned char *mapping, int application, int *error) int opus_multistream_encoder_init (OpusMSEncoder *st, opus_int32 Fs, int channels, int streams, int coupled_streams, const unsigned char *mapping, int application) Initialize a previously allocated multistream encoder state. int opus_multistream_surround_encoder_init (OpusMSEncoder *st, opus_int32 Fs, int channels, int mapping_family, int *streams, int *coupled_streams, unsigned char *mapping, int application) int opus_multistream_encode (OpusMSEncoder *st, const opus_int16 *pcm, int frame_size, unsigned char *data, opus_int32 max_data_bytes) Encodes a multistream Opus frame. int opus_multistream_encode24 (OpusMSEncoder *st, const opus_int32 *pcm, int frame_size, unsigned char *data, opus_int32 max_data_bytes) Encodes a multistream Opus frame. int opus_multistream_encode_float (OpusMSEncoder *st, const float *pcm, int frame_size, unsigned char *data, opus_int32 max_data_bytes) Encodes a multistream Opus frame from floating point input. void opus_multistream_encoder_destroy (OpusMSEncoder *st) Frees an OpusMSEncoder allocated by opus_multistream_encoder_create(). int opus_multistream_encoder_ctl (OpusMSEncoder *st, int request,...) Perform a CTL function on a multistream Opus encoder.</p><h3>Multistream decoder functions</h3><p>opus_int32 opus_multistream_decoder_get_size (int streams, int coupled_streams) Gets the size of an OpusMSDecoder structure. OpusMSDecoder * opus_multistream_decoder_create (opus_int32 Fs, int channels, int streams, int coupled_streams, const unsigned char *mapping, int *error) Allocates and initializes a multistream decoder state. int opus_multistream_decoder_init (OpusMSDecoder *st, opus_int32 Fs, int channels, int streams, int coupled_streams, const unsigned char *mapping) Initialize a previously allocated decoder state object. int opus_multistream_decode (OpusMSDecoder *st, const unsigned char *data, opus_int32 len, opus_int16 *pcm, int frame_size, int decode_fec) Decode a multistream Opus packet. int opus_multistream_decode24 (OpusMSDecoder *st, const unsigned char *data, opus_int32 len, opus_int32 *pcm, int frame_size, int decode_fec) Decode a multistream Opus packet. int opus_multistream_decode_float (OpusMSDecoder *st, const unsigned char *data, opus_int32 len, float *pcm, int frame_size, int decode_fec) Decode a multistream Opus packet with floating point output. int opus_multistream_decoder_ctl (OpusMSDecoder *st, int request,...) Perform a CTL function on a multistream Opus decoder. void opus_multistream_decoder_destroy (OpusMSDecoder *st) Frees an OpusMSDecoder allocated by opus_multistream_decoder_create().</p><h2>Detailed Description</h2>
<p>The multistream API allows individual Opus streams to be combined into a single packet, enabling support for up to 255 channels.</p>
<p>Unlike an elementary Opus stream, the encoder and decoder must negotiate the channel configuration before the decoder can successfully interpret the data in the packets produced by the encoder. Some basic information, such as packet duration, can be computed without any special negotiation.</p>

<p>The format for multistream Opus packets is defined in RFC 7845 and is based on the self-delimited Opus framing described in Appendix B of RFC 6716. Normal Opus packets are just a degenerate case of multistream Opus packets, and can be encoded or decoded with the multistream API by setting streams to 1 when initializing the encoder or decoder.</p>

<p>Multistream Opus streams can contain up to 255 elementary Opus streams. These may be either &quot;uncoupled&quot; or &quot;coupled&quot;, indicating that the decoder is configured to decode them to either 1 or 2 channels, respectively. The streams are ordered so that all coupled streams appear at the beginning.</p>

<p>A mapping table defines which decoded channel i should be used for each input/output (I/O) channel j. This table is typically provided as an unsigned char array. Let i = mapping[j] be the index for I/O channel j. If i &lt; 2*coupled_streams, then I/O channel j is encoded as the left channel of stream (i/2) if i is even, or as the right channel of stream (i/2) if i is odd. Otherwise, I/O channel j is encoded as mono in stream (i - coupled_streams), unless it has the special value 255, in which case it is omitted from the encoding entirely (the decoder will reproduce it as silence). Each value i must either be the special value 255 or be less than streams + coupled_streams.</p>

<p>The output channels specified by the encoder should use the Vorbis channel ordering. A decoder may wish to apply an additional permutation to the mapping the encoder used to achieve a different output channel order (e.g. for outputting in WAV order).</p>

<p>Each multistream packet contains an Opus packet for each stream, and all of the Opus packets in a single multistream packet must have the same duration. Therefore the duration of a multistream packet can be extracted from the TOC sequence of the first stream, which is located at the beginning of the packet, just like an elementary Opus stream:</p>

<pre>int nb_samples;
int nb_frames;
nb_frames = opus_packet_get_nb_frames(data, len);
if (nb_frames &lt; 1)
  return nb_frames;
nb_samples = opus_packet_get_samples_per_frame(data, 48000) * nb_frames;</pre>
<p>The general encoding and decoding process proceeds exactly the same as in the normal <b>Opus Encoder</b> and <b>Opus Decoder</b> APIs. See their documentation for an overview of how to use the corresponding multistream functions.</p> <h2>Typedef Documentation</h2> <h3>typedef struct <b>OpusMSDecoder</b> <b>OpusMSDecoder</b></h3>
<p>Opus multistream decoder state. This contains the complete state of a multistream Opus decoder. It is position independent and can be freely copied.</p>
<p><b>See also</b></p>
<p><b>opus_multistream_decoder_create</b></p>
<p><b>opus_multistream_decoder_init</b></p> <h3>typedef struct <b>OpusMSEncoder</b> <b>OpusMSEncoder</b></h3>
<p>Opus multistream encoder state. This contains the complete state of a multistream Opus encoder. It is position independent and can be freely copied.</p>
<p><b>See also</b></p>
<p><b>opus_multistream_encoder_create</b></p>
<p><b>opus_multistream_encoder_init</b></p> <h2>Function Documentation</h2> <h3>int opus_multistream_decode (<b>OpusMSDecoder</b> * st, const unsigned char * data, <b>opus_int32</b> len, <b>opus_int16</b> * pcm, int frame_size, int decode_fec)</h3>
<p>Decode a multistream Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSDecoder*: Multistream decoder state.
<br/>
<i>data</i> const unsigned char*: Input payload. Use a NULL pointer to indicate packet loss.
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload.</b>
<br/>
<i>pcm</i> opus_int16*: Output signal, with interleaved samples. This must contain room for frame_size*channels samples.
<br/>
<i>frame_size</i> int: The number of samples per channel of available space in <i>pcm</i>. If this is less than the maximum packet duration (120 ms; 5760 for 48kHz), this function will not be capable of decoding some packets. In the case of PLC (data==NULL) or FEC (decode_fec=1), then frame_size needs to be exactly the duration of audio that is missing, otherwise the decoder will not be in the optimal state to decode the next incoming packet. For the PLC and FEC cases, frame_size <b>must</b> be a multiple of 2.5 ms.
<br/>
<i>decode_fec</i> int: Flag (0 or 1) to request that any in-band forward error correction data be decoded. If no such data is available, the frame is decoded as if it were lost.</p>
<p><b>Returns</b></p>
<p>Number of samples decoded on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_decode24 (<b>OpusMSDecoder</b> * st, const unsigned char * data, <b>opus_int32</b> len, <b>opus_int32</b> * pcm, int frame_size, int decode_fec)</h3>
<p>Decode a multistream Opus packet.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSDecoder*: Multistream decoder state.
<br/>
<i>data</i> const unsigned char*: Input payload. Use a NULL pointer to indicate packet loss.
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload.</b>
<br/>
<i>pcm</i> opus_int32*: Output signal, with interleaved samples representing (or slightly exceeding) 24-bit values. This must contain room for frame_size*channels samples.
<br/>
<i>frame_size</i> int: The number of samples per channel of available space in <i>pcm</i>. If this is less than the maximum packet duration (120 ms; 5760 for 48kHz), this function will not be capable of decoding some packets. In the case of PLC (data==NULL) or FEC (decode_fec=1), then frame_size needs to be exactly the duration of audio that is missing, otherwise the decoder will not be in the optimal state to decode the next incoming packet. For the PLC and FEC cases, frame_size <b>must</b> be a multiple of 2.5 ms.
<br/>
<i>decode_fec</i> int: Flag (0 or 1) to request that any in-band forward error correction data be decoded. If no such data is available, the frame is decoded as if it were lost.</p>
<p><b>Returns</b></p>
<p>Number of samples decoded on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_decode_float (<b>OpusMSDecoder</b> * st, const unsigned char * data, <b>opus_int32</b> len, float * pcm, int frame_size, int decode_fec)</h3>
<p>Decode a multistream Opus packet with floating point output.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSDecoder*: Multistream decoder state.
<br/>
<i>data</i> const unsigned char*: Input payload. Use a NULL pointer to indicate packet loss.
<br/>
<i>len</i> <b>opus_int32</b><b>: Number of bytes in payload.</b>
<br/>
<i>pcm</i> opus_int16*: Output signal, with interleaved samples. This must contain room for frame_size*channels samples.
<br/>
<i>frame_size</i> int: The number of samples per channel of available space in <i>pcm</i>. If this is less than the maximum packet duration (120 ms; 5760 for 48kHz), this function will not be capable of decoding some packets. In the case of PLC (data==NULL) or FEC (decode_fec=1), then frame_size needs to be exactly the duration of audio that is missing, otherwise the decoder will not be in the optimal state to decode the next incoming packet. For the PLC and FEC cases, frame_size <b>must</b> be a multiple of 2.5 ms.
<br/>
<i>decode_fec</i> int: Flag (0 or 1) to request that any in-band forward error correction data be decoded. If no such data is available, the frame is decoded as if it were lost.</p>
<p><b>Returns</b></p>
<p>Number of samples decoded on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3><b>OpusMSDecoder</b> * opus_multistream_decoder_create (<b>opus_int32</b> Fs, int channels, int streams, int coupled_streams, const unsigned char * mapping, int * error)</h3>
<p>Allocates and initializes a multistream decoder state. Call <b>opus_multistream_decoder_destroy()</b> to release this object when finished.</p>
<p><b>Parameters</b></p>
<p><i>Fs</i> <b>opus_int32</b><b>: Sampling rate to decode at (in Hz). This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels to output. This must be at most 255. It may be different from the number of coded channels (streams + coupled_streams).
<br/>
<i>streams</i> int: The total number of streams coded in the input. This must be no more than 255.
<br/>
<i>coupled_streams</i> int: Number of streams to decode as coupled (2 channel) streams. This must be no larger than the total number of streams. Additionally, The total number of coded channels (streams + coupled_streams) must be no more than 255.
<br/>
<i>mapping</i> const unsigned char[channels]: Mapping from coded channels to output channels, as described in <b>Opus Multistream API</b>.
<br/>
<i>error</i> int *: Returns <b>OPUS_OK</b> on success, or an error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_decoder_ctl (<b>OpusMSDecoder</b> * st, int request, ...)</h3>
<p>Perform a CTL function on a multistream Opus decoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSDecoder*: Multistream decoder state.
<br/>
<i>request</i> This and all remaining parameters should be replaced by one of the convenience macros in <b>Generic CTLs</b>, <b>Decoder related CTLs</b>, or <b>Multistream specific encoder and decoder CTLs</b>.</p>
<p><b>See also</b></p>
<p><b>Generic CTLs</b></p>
<p><b>Decoder related CTLs</b></p>

<p><b>Multistream specific encoder and decoder CTLs</b></p> <h3>void opus_multistream_decoder_destroy (<b>OpusMSDecoder</b> * st)</h3>
<p>Frees an <b>OpusMSDecoder</b><b> allocated by </b><b>opus_multistream_decoder_create()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>st</i> <b>OpusMSDecoder</b><b>: Multistream decoder state to be freed.</b></p> <h3><b>opus_int32</b> opus_multistream_decoder_get_size (int streams, int coupled_streams)</h3>
<p>Gets the size of an <b>OpusMSDecoder</b><b> structure.</b></p>
<p><b>Parameters</b></p>
<p><i>streams</i> int: The total number of streams coded in the input. This must be no more than 255.
<br/>
<i>coupled_streams</i> int: Number streams to decode as coupled (2 channel) streams. This must be no larger than the total number of streams. Additionally, The total number of coded channels (streams + coupled_streams) must be no more than 255.</p>
<p><b>Returns</b></p>
<p>The size in bytes on success, or a negative error code (see <b>Error codes</b>) on error.</p> <h3>int opus_multistream_decoder_init (<b>OpusMSDecoder</b> * st, <b>opus_int32</b> Fs, int channels, int streams, int coupled_streams, const unsigned char * mapping)</h3>
<p>Initialize a previously allocated decoder state object. The memory pointed to by <i>st</i> must be at least the size returned by <b>opus_multistream_encoder_get_size()</b>. This is intended for applications which use their own allocator instead of malloc. To reset a previously initialized state, use the <b>OPUS_RESET_STATE</b> CTL.</p>
<p><b>See also</b></p>
<p><b>opus_multistream_decoder_create</b></p>
<p>opus_multistream_deocder_get_size</p> <p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state to initialize.
<br/>
<i>Fs</i> <b>opus_int32</b><b>: Sampling rate to decode at (in Hz). This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels to output. This must be at most 255. It may be different from the number of coded channels (streams + coupled_streams).
<br/>
<i>streams</i> int: The total number of streams coded in the input. This must be no more than 255.
<br/>
<i>coupled_streams</i> int: Number of streams to decode as coupled (2 channel) streams. This must be no larger than the total number of streams. Additionally, The total number of coded channels (streams + coupled_streams) must be no more than 255.
<br/>
<i>mapping</i> const unsigned char[channels]: Mapping from coded channels to output channels, as described in <b>Opus Multistream API</b>.</p>
<p><b>Returns</b></p>
<p><b>OPUS_OK</b> on success, or an error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_encode (<b>OpusMSEncoder</b> * st, const <b>opus_int16</b> * pcm, int frame_size, unsigned char * data, <b>opus_int32</b> max_data_bytes)</h3>
<p>Encodes a multistream Opus frame.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state.
<br/>
<i>pcm</i> const opus_int16*: The input signal as interleaved samples. This must contain frame_size*channels samples.
<br/>
<i>frame_size</i> int: Number of samples per channel in the input signal. This must be an Opus frame size for the encoder's sampling rate. For example, at 48 kHz the permitted values are 120, 240, 480, 960, 1920, and 2880. Passing in a duration of less than 10 ms (480 samples at 48 kHz) will prevent the encoder from using the LPC or hybrid modes.
<br/>
<i>data</i> unsigned char*: Output payload. This must contain storage for at least <i>max_data_bytes</i>.
<br/>
<i>max_data_bytes</i> <b>opus_int32</b><b>: Size of the allocated memory for the output payload. This may be used to impose an upper limit on the instant bitrate, but should not be used as the only bitrate control. Use </b><b>OPUS_SET_BITRATE</b><b> to control the bitrate.</b></p>
<p><b>Returns</b></p>
<p>The length of the encoded packet (in bytes) on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_encode24 (<b>OpusMSEncoder</b> * st, const <b>opus_int32</b> * pcm, int frame_size, unsigned char * data, <b>opus_int32</b> max_data_bytes)</h3>
<p>Encodes a multistream Opus frame.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state.
<br/>
<i>pcm</i> const opus_int32*: The input signal as interleaved samples representing (or slightly exceeding) 24-bit values. This must contain frame_size*channels samples.
<br/>
<i>frame_size</i> int: Number of samples per channel in the input signal. This must be an Opus frame size for the encoder's sampling rate. For example, at 48 kHz the permitted values are 120, 240, 480, 960, 1920, and 2880. Passing in a duration of less than 10 ms (480 samples at 48 kHz) will prevent the encoder from using the LPC or hybrid modes.
<br/>
<i>data</i> unsigned char*: Output payload. This must contain storage for at least <i>max_data_bytes</i>.
<br/>
<i>max_data_bytes</i> <b>opus_int32</b><b>: Size of the allocated memory for the output payload. This may be used to impose an upper limit on the instant bitrate, but should not be used as the only bitrate control. Use </b><b>OPUS_SET_BITRATE</b><b> to control the bitrate.</b></p>
<p><b>Returns</b></p>
<p>The length of the encoded packet (in bytes) on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_encode_float (<b>OpusMSEncoder</b> * st, const float * pcm, int frame_size, unsigned char * data, <b>opus_int32</b> max_data_bytes)</h3>
<p>Encodes a multistream Opus frame from floating point input.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state.
<br/>
<i>pcm</i> const float*: The input signal as interleaved samples with a normal range of +/-1.0. Samples with a range beyond +/-1.0 are supported but will be clipped by decoders using the integer API and should only be used if it is known that the far end supports extended dynamic range. This must contain frame_size*channels samples.
<br/>
<i>frame_size</i> int: Number of samples per channel in the input signal. This must be an Opus frame size for the encoder's sampling rate. For example, at 48 kHz the permitted values are 120, 240, 480, 960, 1920, and 2880. Passing in a duration of less than 10 ms (480 samples at 48 kHz) will prevent the encoder from using the LPC or hybrid modes.
<br/>
<i>data</i> unsigned char*: Output payload. This must contain storage for at least <i>max_data_bytes</i>.
<br/>
<i>max_data_bytes</i> <b>opus_int32</b><b>: Size of the allocated memory for the output payload. This may be used to impose an upper limit on the instant bitrate, but should not be used as the only bitrate control. Use </b><b>OPUS_SET_BITRATE</b><b> to control the bitrate.</b></p>
<p><b>Returns</b></p>
<p>The length of the encoded packet (in bytes) on success or a negative error code (see <b>Error codes</b>) on failure.</p> <h3><b>OpusMSEncoder</b> * opus_multistream_encoder_create (<b>opus_int32</b> Fs, int channels, int streams, int coupled_streams, const unsigned char * mapping, int application, int * error)</h3>
<p>Allocates and initializes a multistream encoder state. Call <b>opus_multistream_encoder_destroy()</b> to release this object when finished.</p>
<p><b>Parameters</b></p>
<p><i>Fs</i> <b>opus_int32</b><b>: Sampling rate of the input signal (in Hz). This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels in the input signal. This must be at most 255. It may be greater than the number of coded channels (streams + coupled_streams).
<br/>
<i>streams</i> int: The total number of streams to encode from the input. This must be no more than the number of channels.
<br/>
<i>coupled_streams</i> int: Number of coupled (2 channel) streams to encode. This must be no larger than the total number of streams. Additionally, The total number of encoded channels (streams + coupled_streams) must be no more than the number of input channels.
<br/>
<i>mapping</i> const unsigned char[channels]: Mapping from encoded channels to input channels, as described in <b>Opus Multistream API</b>. As an extra constraint, the multistream encoder does not allow encoding coupled streams for which one channel is unused since this is never a good idea.
<br/>
<i>application</i> int: The target encoder application. This must be one of the following:</p>
<dl> 
<dt><b></b><b>OPUS_APPLICATION_VOIP</b><b> </b></dt> 
 
 
<dd>Process signal for improved speech intelligibility.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_AUDIO</b><b> </b></dt> 
 
 
<dd>Favor faithfulness to the original input.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_RESTRICTED_LOWDELAY</b><b> </b></dt> 
 
 
<dd>Configure the minimum possible coding delay by disabling certain modes of operation.  </dd>
</dl>
<p><i>error</i> int *: Returns <b>OPUS_OK</b> on success, or an error code (see <b>Error codes</b>) on failure.</p> <h3>int opus_multistream_encoder_ctl (<b>OpusMSEncoder</b> * st, int request, ...)</h3>
<p>Perform a CTL function on a multistream Opus encoder. Generally the request and subsequent arguments are generated by a convenience macro.</p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state.
<br/>
<i>request</i> This and all remaining parameters should be replaced by one of the convenience macros in <b>Generic CTLs</b>, <b>Encoder related CTLs</b>, or <b>Multistream specific encoder and decoder CTLs</b>.</p>
<p><b>See also</b></p>
<p><b>Generic CTLs</b></p>
<p><b>Encoder related CTLs</b></p>

<p><b>Multistream specific encoder and decoder CTLs</b></p> <h3>void opus_multistream_encoder_destroy (<b>OpusMSEncoder</b> * st)</h3>
<p>Frees an <b>OpusMSEncoder</b><b> allocated by </b><b>opus_multistream_encoder_create()</b><b>.</b></p>
<p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state to be freed.</p> <h3><b>opus_int32</b> opus_multistream_encoder_get_size (int streams, int coupled_streams)</h3>
<p>Gets the size of an <b>OpusMSEncoder</b> structure.</p>
<p><b>Parameters</b></p>
<p><i>streams</i> int: The total number of streams to encode from the input. This must be no more than 255.
<br/>
<i>coupled_streams</i> int: Number of coupled (2 channel) streams to encode. This must be no larger than the total number of streams. Additionally, The total number of encoded channels (streams + coupled_streams) must be no more than 255.</p>
<p><b>Returns</b></p>
<p>The size in bytes on success, or a negative error code (see <b>Error codes</b>) on error.</p> <h3>int opus_multistream_encoder_init (<b>OpusMSEncoder</b> * st, <b>opus_int32</b> Fs, int channels, int streams, int coupled_streams, const unsigned char * mapping, int application)</h3>
<p>Initialize a previously allocated multistream encoder state. The memory pointed to by <i>st</i> must be at least the size returned by <b>opus_multistream_encoder_get_size()</b>. This is intended for applications which use their own allocator instead of malloc. To reset a previously initialized state, use the <b>OPUS_RESET_STATE</b> CTL.</p>
<p><b>See also</b></p>
<p><b>opus_multistream_encoder_create</b></p>
<p><b>opus_multistream_encoder_get_size</b></p> <p><b>Parameters</b></p>
<p><i>st</i> OpusMSEncoder*: Multistream encoder state to initialize.
<br/>
<i>Fs</i> <b>opus_int32</b><b>: Sampling rate of the input signal (in Hz). This must be one of 8000, 12000, 16000, 24000, or 48000.</b>
<br/>
<i>channels</i> int: Number of channels in the input signal. This must be at most 255. It may be greater than the number of coded channels (streams + coupled_streams).
<br/>
<i>streams</i> int: The total number of streams to encode from the input. This must be no more than the number of channels.
<br/>
<i>coupled_streams</i> int: Number of coupled (2 channel) streams to encode. This must be no larger than the total number of streams. Additionally, The total number of encoded channels (streams + coupled_streams) must be no more than the number of input channels.
<br/>
<i>mapping</i> const unsigned char[channels]: Mapping from encoded channels to input channels, as described in <b>Opus Multistream API</b>. As an extra constraint, the multistream encoder does not allow encoding coupled streams for which one channel is unused since this is never a good idea.
<br/>
<i>application</i> int: The target encoder application. This must be one of the following:</p>
<dl> 
<dt><b></b><b>OPUS_APPLICATION_VOIP</b><b> </b></dt> 
 
 
<dd>Process signal for improved speech intelligibility.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_AUDIO</b><b> </b></dt> 
 
 
<dd>Favor faithfulness to the original input.  </dd> 
<dt><b></b><b>OPUS_APPLICATION_RESTRICTED_LOWDELAY</b><b> </b></dt> 
 
 
<dd>Configure the minimum possible coding delay by disabling certain modes of operation.  </dd>
</dl> <p><b>Returns</b></p>
<p><b>OPUS_OK</b> on success, or an error code (see <b>Error codes</b>) on failure.</p> <h3><b>OpusMSEncoder</b> * opus_multistream_surround_encoder_create (<b>opus_int32</b> Fs, int channels, int mapping_family, int * streams, int * coupled_streams, unsigned char * mapping, int application, int * error)</h3> <h3><b>opus_int32</b> opus_multistream_surround_encoder_get_size (int channels, int mapping_family)</h3> <h3>int opus_multistream_surround_encoder_init (<b>OpusMSEncoder</b> * st, <b>opus_int32</b> Fs, int channels, int mapping_family, int * streams, int * coupled_streams, unsigned char * mapping, int application)</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
