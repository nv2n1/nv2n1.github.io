---
title: "opus_custom.h(3)"
name: "opus_custom-h"
section: "3"
letter: "o"
url: "/docs/linux/man/3-opus_custom-h/"
description: "opus_custom.h – Opus-Custom reference implementation API."
---

<p>opus_custom.h – Opus-Custom reference implementation API.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'opus_defines.h'</code></pre><h3>Macros</h3><pre><code>#define OPUS_CUSTOM_EXPORT
#define OPUS_CUSTOM_EXPORT_STATIC</code></pre><h3>Typedefs</h3><pre><code>typedef struct OpusCustomEncoder OpusCustomEncoder
Contains the state of an encoder. typedef struct OpusCustomDecoder OpusCustomDecoder
State of the decoder. typedef struct OpusCustomMode OpusCustomMode
The mode contains all the information necessary to create an encoder.</code></pre><h3>Functions</h3><p>OpusCustomMode * opus_custom_mode_create (opus_int32 Fs, int frame_size, int *error) Creates a new mode struct. void opus_custom_mode_destroy (OpusCustomMode *mode) Destroys a mode struct. int opus_custom_encoder_get_size (const OpusCustomMode *mode, int channels) Gets the size of an OpusCustomEncoder structure. OpusCustomEncoder * opus_custom_encoder_create (const OpusCustomMode *mode, int channels, int *error) Creates a new encoder state. void opus_custom_encoder_destroy (OpusCustomEncoder *st) Destroys an encoder state. int opus_custom_encode_float (OpusCustomEncoder *st, const float *pcm, int frame_size, unsigned char *compressed, int maxCompressedBytes) Encodes a frame of audio. int opus_custom_encode (OpusCustomEncoder *st, const opus_int16 *pcm, int frame_size, unsigned char *compressed, int maxCompressedBytes) Encodes a frame of audio. int opus_custom_encode24 (OpusCustomEncoder *st, const opus_int32 *pcm, int frame_size, unsigned char *compressed, int maxCompressedBytes) Encodes a frame of audio. int opus_custom_encoder_ctl (OpusCustomEncoder *OPUS_RESTRICT st, int request,...) Perform a CTL function on an Opus custom encoder. int opus_custom_decoder_get_size (const OpusCustomMode *mode, int channels) Gets the size of an OpusCustomDecoder structure. int opus_custom_decoder_init (OpusCustomDecoder *st, const OpusCustomMode *mode, int channels) Initializes a previously allocated decoder state The memory pointed to by st must be the size returned by opus_custom_decoder_get_size. OpusCustomDecoder * opus_custom_decoder_create (const OpusCustomMode *mode, int channels, int *error) Creates a new decoder state. void opus_custom_decoder_destroy (OpusCustomDecoder *st) Destroys a decoder state. int opus_custom_decode_float (OpusCustomDecoder *st, const unsigned char *data, int len, float *pcm, int frame_size) Decode an opus custom frame with floating point output. int opus_custom_decode (OpusCustomDecoder *st, const unsigned char *data, int len, opus_int16 *pcm, int frame_size) Decode an opus custom frame. int opus_custom_decode24 (OpusCustomDecoder *st, const unsigned char *data, int len, opus_int32 *pcm, int frame_size) Decode an opus custom frame. int opus_custom_decoder_ctl (OpusCustomDecoder *OPUS_RESTRICT st, int request,...) Perform a CTL function on an Opus custom decoder.</p><h2>Detailed Description</h2>
<p>Opus-Custom reference implementation API.</p>

 <h2>Macro Definition Documentation</h2> <h3>#define OPUS_CUSTOM_EXPORT</h3> <h3>#define OPUS_CUSTOM_EXPORT_STATIC</h3> <h2>Author</h2>
<p>Generated automatically by Doxygen for Opus from the source code.</p>
