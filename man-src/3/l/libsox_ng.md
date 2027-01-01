---
title: "libsox_ng(3)"
name: "libsox_ng"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libsox_ng/"
description: "libsox_ng, another audio file format and effect library"
---

<p>libsox_ng, another audio file format and effect library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sox_ng.h&gt;
int sox_format_init(void);
void sox_format_quit(void);
sox_format_t *sox_open_read(char const *path, sox_signalinfo_t const *signal, sox_encodinginfo_t const *encoding, char const *filetype);
sox_format_t *sox_open_write(char const *filename, sox_signalinfo_t const *signal, sox_encodinginfo_t const *encoding, char const *filetype, sox_oob_t const *oob, sox_bool (*overwrite_permitted)(char const *filename));
size_t sox_read(sox_format_t *format, sox_sample_t *buf, size_t len);
size_t sox_write(sox_format_t *format, sox_sample_t const *buf, size_t len);
int sox_seek(sox_format_t *format, size_t offset, int whence);
int sox_close(sox_format_t *format);
sox_effect_handler_t const *sox_find_effect(char const *name);
sox_effect_t *sox_create_effect(sox_effect_handler_t const *effect);
int sox_effect_options(sox_effect_t *effect, int argc, char * const argv[]);
sox_effects_chain_t *sox_create_effects_chain(sox_encodinginfo_t const *in_enc, sox_encodinginfo_t const *out_enc);
int sox_add_effect(sox_effects_chain_t *chain, sox_effect_t *effect, sox_signalinfo_t *in, sox_signalinfo_t const *out);
void sox_delete_effects_chain(sox_effects_chain_t *ecp);</code></pre><p>cc file.c -o file -lsox_ng</p><h2>TYPES</h2>
<p>The following structures describe audio file formats and how they encode samples:</p>

<pre>typedef struct sox_format_t {
  char         *filename;       /* File name                        */
  sox_signalinfo_t   signal;    /* Signal specifications            */
  sox_encodinginfo_t encoding;  /* Encoding/decoding specifications */
  char         *filetype;       /* Type of file, &quot;wav&quot; etc.         */
  sox_oob_t    oob;             /* Out-of-band data                 */
  sox_bool     seekable;        /* Can we seek in this file?        */
  char         mode;            /* Read or write mode ('r' or 'w')  */
  sox_uint64_t olength;         /* Samples * chans written to file  */
  sox_uint64_t clips;           /* Incremented if clipping occurs   */
  int          sox_errno;       /* Failure error code               */
  char         sox_errstr[256]; /* Failure error text               */
  ...
} sox_format_t;
typedef double sox_rate_t;      /* sample frames per second         */
typedef struct sox_signalinfo_t {
  sox_rate_t   rate;      /* samples per second, 0 if unknown       */
  unsigned     channels;  /* number of sound channels, 0 if unknown */
  unsigned     precision; /* bits per sample, 0 if unknown          */
  sox_uint64_t length;    /* samples * chans in file, 0 if unknown  */
  ...
} sox_signalinfo_t;
typedef struct sox_encodinginfo_t {
  sox_encoding_t encoding;      /* format of sample numbers         */
  unsigned bits_per_sample;     /* 0 if unknown or variable;
                                 * uncompressed value if lossless;
                                 * compressed value if lossy        */
  double compression;           /* compression factor if applicable */
  sox_option_t reverse_bytes;   /* should bytes be reversed?        */
  sox_option_t reverse_nibbles; /* should nibbles be reversed?      */
  sox_option_t reverse_bits;    /* should bits be reversed?         */
  sox_bool opposite_endian;     /* reverse the default endianness?  */
} sox_encodinginfo_t;
typedef struct sox_oob_t {
  sox_comments_t   comments;         /* comment strings as id=value */
  sox_instrinfo_t  instr;               /* instrument specification */
  sox_loopinfo_t   loops[SOX_MAX_NLOOPS];  /* looping specification */
} sox_oob_t;
typedef char **sox_comments_t;
typedef sox_int32_t sox_sample_t;   /* native SoX audio sample type */
typedef enum sox_option_t {
  sox_option_no,                     /* option specified as no  = 0 */
  sox_option_yes,                    /* option specified as yes = 1 */
  sox_option_default                 /* option unspecified      = 2 */
} sox_option_t;
typedef enum sox_bool {
  sox_false,                                           /* false = 0 */
  sox_true                                             /* true  = 1 */
} sox_bool;
typedef enum sox_encoding_t {
SOX_ENCODING_UNKNOWN   ,/* encoding has not yet been determined      */
SOX_ENCODING_SIGN2     ,/* signed linear 2's comp: Mac               */
SOX_ENCODING_UNSIGNED  ,/* unsigned linear: Sound Blaster            */
SOX_ENCODING_FLOAT     ,/* floating point (binary format)            */
SOX_ENCODING_FLOAT_TEXT,/* floating point (text format)              */
SOX_ENCODING_FLAC      ,/* FLAC compression                          */
SOX_ENCODING_HCOM      ,/* Mac FSSD files with Huffman compression   */
SOX_ENCODING_WAVPACK   ,/* WavPack with integer samples              */
SOX_ENCODING_WAVPACKF  ,/* WavPack with float samples                */
SOX_ENCODING_ULAW      ,/* u-law signed logs: US telephony/SPARC     */
SOX_ENCODING_ALAW      ,/* A-law signed logs: non-US telephony/Psion */
SOX_ENCODING_G721      ,/* G.721 4-bit ADPCM                         */
SOX_ENCODING_G723      ,/* G.723 3 or 5 bit ADPCM                    */
SOX_ENCODING_CL_ADPCM  ,/* Creative Labs 8-&gt;2,3,4-bit compressed PCM */
SOX_ENCODING_CL_ADPCM16,/* Creative Labs 16-&gt;4-bit compressed PCM    */
SOX_ENCODING_MS_ADPCM  ,/* Microsoft compressed PCM                  */
SOX_ENCODING_IMA_ADPCM ,/* IMA compressed PCM                        */
SOX_ENCODING_OKI_ADPCM ,/* Dialogic/OKI compressed PCM               */
SOX_ENCODING_DPCM      ,/* Differential PCM: Fasttracker 2 (xi)      */
SOX_ENCODING_DWVW      ,/* Delta Width Variable Word                 */
SOX_ENCODING_DWVWN     ,/* Delta Width Variable Word N-bit           */
SOX_ENCODING_GSM       ,/* GSM 6.10 33byte frame lossy compression   */
SOX_ENCODING_MP3       ,/* MP3 compression                           */
SOX_ENCODING_VORBIS    ,/* Vorbis compression                        */
SOX_ENCODING_AMR_WB    ,/* AMR-WB compression                        */
SOX_ENCODING_AMR_NB    ,/* AMR-NB compression                        */
SOX_ENCODING_CVSD      ,/* Continuously Variable Slope Delta         */
SOX_ENCODING_LPC10     ,/* Linear Predictive Coding                  */
SOX_ENCODING_OPUS      ,/* Opus compression                          */
SOX_ENCODING_DSD       ,/* Direct Stream Digital                     */
SOX_ENCODINGS           /* end of list marker                        */
} sox_encoding_t;

</pre> <h2>DESCRIPTION</h2>
<p><i>libsox_ng</i> is a library of sound sample file format readers/writers and sound effects processors. It is mainly developed to be used by SoX but any audio application might find it useful.</p>
<p>This is not really a manual for the libsox_ng API; it is an introduction to the basic operations for reading and writing audio files and how to use effect chains, followed by notes on how to write new format handlers and effects. For an exhaustive description of the libsox_ng API see http://martinwguy.net/test/soxygen/sox_8h.html</p>
<dl> 
<dt><b>int sox_format_init(void)</b></dt> 
<dd><b>sox_format_init()</b> performs initialization required by all file format handlers. If compiled with dynamic library support, this will detect and initialize all external libraries. It should be called before any file operations are performed.</dd> 
<dt><b>void sox_format_quit(void)</b></dt> 
<dd><b>sox_format_quit()</b> performs cleanup related to all file format handlers and should be called after all file operations are completed.</dd> 
<dt><b>sox_format_t *sox_open_read(char const *<i>path</i><b>, sox_signalinfo_t const *</b><i>signal</i><b>, sox_encodinginfo_t const *</b><i>encoding</i><b>, char const *</b><i>filetype</i><b>)</b></b></dt> 
<dd><b>sox_open_read()</b> opens a file for reading. A special name of `<b>-</b>' reads data from stdin. If <i>signal</i> is not NULL, it specifies the properties of the audio signal such as the sample rate or the number of channels. If <i>encoding</i> is not NULL it specifies the sample encoding. Both <i>signal</i> and <i>encoding</i> are normally only needed for headerless audio files where that information is not stored in the file. If <i>filetype</i> is not NULL, it specifies the file type as the short strings listed in <b><a href="/docs/linux/man/7-soxformat_ng/">soxformat_ng</a>(7)</b>; otherwise, the file's type is guessed from the filename extension and/or the file's contents. <p>Upon successful completion, <b>sox_open_read()</b> returns a pointer to a filled <i>sox_format_t</i>, which should eventually be closed with <b>sox_close()</b>, or NULL otherwise. Currently there is no way to determine the reason for failure except for the error message printed on the standard error output (stderr).</p> </dd> 
<dt><b>sox_format_t *sox_open_write(char const *<i>filename</i><b>, sox_signalinfo_t const *</b><i>signal</i><b>, sox_encodinginfo_t const *</b><i>encoding</i><b>, char const *</b><i>filetype</i><b>, sox_oob_t const *</b><i>oob</i><b>, sox_bool (*overwrite_permitted)(char const *</b><i>filename</i><b>))</b></b></dt> 
<dd><b>sox_open_write()</b> opens the named file for writing. A special name of `<b>-</b>' writes data to stdout. If <i>signal</i> is not NULL, it specifies the data format of the output file; the <i>signal</i> structure filled in by <b>sox_open_read()</b> can be used to copy data in the same format. If <i>encoding</i> is not NULL, it specifies the desired sample encoding. Since most file formats can encode data in different ways, this usually has to be specified; if it is NULL, a default is used. If <i>filetype</i> is not NULL, it specifies the type of file to write, using the short strings listed in <b><a href="/docs/linux/man/7-soxformat_ng/">soxformat_ng</a></b>(7); otherwise, the file type is that of the filename's extension. If <i>oob</i> is not NULL and the file type supports comments and other out-of-band data like loop points and instrument information, these are stored in the file header. If <i>overwrite</i> is not NULL and the file already exists, the function is called with the filename as its argument to determine whether the file should be overwritten. If it is NULL, existing files are overwritten. <p><b>sox_open_write()</b> returns a pointer to a <i>sox_format_t</i> which must be closed with <b>sox_close()</b>, or NULL if it fails. Like <b>sox_open_read()</b>, there is no way to determine the reason for failure except for the error message it prints.</p> </dd> 
<dt><b>size_t sox_read(sox_format_t *<i>format</i><b>, sox_sample_t *</b><i>buf</i><b>, size_t </b><i>len</i><b>)</b></b></dt> 
<dd><b>sox_read()</b> reads <i>len</i> samples into <i>buf</i> using the format handler specified by <i>format</i>. It is the caller's responsibility to provide a large enough buffer for up to <i>len</i> samples. All data is converted to 32-bit signed samples before being placed in <i>buf</i>. The value of <i>len</i> is the total number of samples (number of sample frames multiplied by the number of channels) and if its value is not a multiple of the number of channels, anything might happen. <p>It returns the number of samples read, which may be less tha the number requested, or zero at the end of the file or if an error occurred. <b>sox_read()</b>'s return value does not distinguish between the end of a file and an error but you can inspect <b>format-&gt;sox_errno</b> to tell the difference. It should be <b>SOX_SUCCESS</b> or <b>SOX_EOF</b> unless some other error has occurred previously; you can clear <b>format-&gt;sox_errno</b> to 0 beforehand to be sure and, if it's something other than <b>SOX_SUCCESS</b>, there will be a more explicit reason in <b>format-&gt;sox_errstr</b>.</p> </dd> 
<dt><b>size_t sox_read(sox_format_t *<i>format</i><b>, sox_sample_t *</b><i>buf</i><b>, size_t </b><i>len</i><b>)</b></b></dt> 
<dd><b>sox_read()</b> returns the number of samples successfully read, If an error occurs or the end of the file has been reached, the return value is zero or <b>SOX_EOF</b>, depending on the function.</dd> 
<dt><b>size_t sox_write(sox_format_t *<i>format</i><b>, sox_sample_t const *</b><i>buf</i><b>, size_t </b><i>len</i><b>)</b></b></dt> 
<dd><b>sox_write()</b> writes <i>len</i> samples from <i>buf</i> to the file described by <i>format</i> and the 32-bit signed data in <i>buf</i> are converted according to the format. The value of <i>len</i> is the total samples and must be divisible by the number of channels, otherwise unexpected things will occur. It returns the actual number of samples encoded, zero if an error occurred.</dd> 
<dt><b>int sox_seek(sox_format_t *<i>format</i><b>, size_t </b><i>offset</i><b>, int </b><i>whence</i><b>)</b></b></dt> 
<dd><b>sox_seek()</b> repositions the offset of the file associated with <i>format</i> to the given <i>offset</i>. On success, it returns <b>SOX_SUCCESS</b>; <b>SOX_EOF</b> otherwise. Since <b>sox_read()</b> and <b>sox_write()</b> carry out complex transformations of files' data, its usefulness is questionable.</dd> 
<dt><b>int sox_close(sox_format_t *<i>format</i><b>)</b></b></dt> 
<dd><b>sox_close()</b> disassociates a <b>format</b> from its underlying file. If the format handler was being used for output, any buffered data are written out first. It returns <b>SOX_SUCCESS</b> if all went well; if not, <b>SOX_EOF</b> or, occasionally, some other error code. Like <b>sox_open_read()</b> and <b>sox_open_write()</b>, there is currently no way to determine the precise reason for failure other than the messages printed to stderr. In either case, no further use should be made to the handle, not even another call to <b>sox_close()</b>.</dd>
</dl> <h2>EFFECTS</h2>
<dl> 
<dt><b>sox_effect_handler_t const *sox_find_effect(char const *<i>name</i><b>)</b></b></dt> 
<dd><b>sox_find_effect()</b> returns a pointer to the named effect's handler if it exists, NULL otherwise.</dd> 
<dt><b>sox_effect_t *sox_create_effect(sox_effect_handler_t const *<i>effect</i><b>)</b></b></dt> 
<dd><b>sox_create_effect()</b> instantiates an effect into a <i>sox_effect_t</i> given its <i>handler</i>. Any missing methods are automatically set to the appropriate <b>nothing</b> method. It returns a pointer to the new effect or NULL if it was not found or had problems starting up.</dd> 
<dt><b>int sox_effect_options(sox_effect_t *<i>effect</i><b>, int </b><i>argc</i><b>, char * const </b><i>argv</i><b>[])</b></b></dt> 
<dd><b>sox_effect_options()</b> passes options into an effect to control its behavior. If it succeeds, <i>effect-&gt;in_signal</i> should contain the rate and channel count at which it requires input data and <i>effect-&gt;out_signal</i> the rate and channel count it outputs. When it is present, this information is used to ensure that appropriate effects are placed in the effects chain to handle any needed conversions. It returns the number of arguments consumed or <b>SOX_EOF</b> if any invalid options were passed. <p>Setting options is only supported before the effect is started. The behavior is undefined if its called when the effect has already started.</p> </dd> 
<dt><b>sox_effects_chain_t *sox_create_effects_chain(sox_encodinginfo_t const *<i>in_enc</i><b>, sox_encodinginfo_t const *</b><i>out_enc</i><b>)</b></b></dt> 
<dd><b>sox_create_effects_chain()</b> creates an effects chain to which effects can be added. <i>in_enc</i> and <i>out_enc</i> are the signal encoding of the chain's input and output. The pointers to <i>in_enc</i> and <i>out_enc</i> are stored internally, so their memory should not be freed until the effect chain has been deleted. Their values may change to reflect new input or output encodings when effects start up or are restarted. It returns a pointer to the new chain or NULL if something went wrong.</dd> 
<dt><b>int sox_add_effect(sox_effects_chain_t *<i>chain</i><b>, sox_effect_t *</b><i>effect</i><b>, sox_signalinfo_t  *</b><i>in</i><b>, sox_signalinfo_t  const  *</b><i>out</i><b>)</b></b></dt> 
<dd><b>sox_add_effect</b> adds an effect to a chain. <i>in</i> specifies the input signal info for the effect, <i>out</i> is a suggestion as to what the output signal should be but, depending on the effect options given and on <i>in</i>, the effect may choose a different encoding such as changing the number of channels or the sample rate. Whatever output rate and channels the effect produces are written back to <i>in</i> ready to be passed to subsequent calls of <b>sox_add_effect</b> so that changes propagate to each new effect. It returns SOX_SUCCESS if it was successful.</dd> 
<dt><b>void sox_delete_effects_chain(sox_effects_chain_t  *<i>ecp</i><b>)</b></b></dt> 
<dd><b>sox_delete_effects_chain()</b> closes an effects chain down and releases any resources reserved during the creation of the chain. It also deletes all the effects in the chain.</dd>
</dl> <h2>EXAMPLES</h2>
<p>SoX includes skeleton C files to assist you in writing new formats (<b>skelform.c</b>) and effects (<b>skeleff.c</b>). New formats can often just deal with the header and then use <b>raw.c</b>'s routines for reading and writing.</p>
<p><b>example0.c</b> and <b>example1.c</b> are a good starting point to see how to write applications using <b>libsox_ng</b> and <b>sox_ng.c</b> itself is also a good reference.</p> <h2>INTERNALS</h2>
<p>SoX's formats and effects operate with an internal sample format of signed 32-bit integers. The data processing routines are called with buffers of these samples and buffer sizes which refer to the number of samples processed, not the number of bytes. File readers translate input samples to signed 32-bit integers and return the number of samples read. For example, data in linear signed byte format is left-shifted 24 bits.</p>
<p>Representing samples as integers can cause problems when processing audio. For example, if an effect to mix down left and right channels into one monophonic channel were to use the obvious</p>

<pre>   *obuf++ = (*ibuf++ + *ibuf++)/2;

</pre><p>distortion may occur since the intermediate addition can overflow 32 bits.</p>
<pre>   *obuf++ = *ibuf++/2 + *ibuf++/2;

</pre><p>would get round the overflow but at the expense of the least significant bit.</p><p>Stereo data is stored with the left and right speaker data in successive samples and quadraphonic data is stored left front, right front, left rear, right rear.</p> <h2>FORMATS</h2>
<p>A <i>format</i> is responsible for translating between sound sample files and an internal buffer. The internal buffer is stored in signed longs with a fixed sampling rate. The <i>format</i> operates from two data structures: a format structure and a private structure.</p>
<p>The format structure contains a list of control parameters for the audio: sampling rate, data size (8, 16 or 32 bits), encoding (unsigned, signed, floating point etc.), and the number of sound channels. It also contains other state information: whether the sample file needs to be byte-swapped, whether <b>sox_seek()</b> will work, its suffix, its file stream pointer, its <i>format</i> pointer and the format's private structure.</p>
<p>The <i>private</i> area is a preallocated data array for the <i>format</i> to use however it wishes. It should have a defined data structure and cast the array to that structure. See <b>voc.c</b> for an example of the use of a private data area. <b>voc.c</b> has to track the number of samples it writes and, when finishing, seek back to the beginning of the file and write it into the header. The private area is usually not very large and some effects, such as <b>echo</b>, <b>lsx_malloc()</b> larger areas for delay lines and such.</p>
<p>A <i>format</i> has 6 routines:</p>
<dl> 
<dt>startread</dt> 
<dd>Set up the format parameters, read in a data header and do anything else that needs to be done.</dd> 
<dt>read</dt> 
<dd>Given a buffer and a length, read up to that many samples, transform them into signed long integers, and copy them into the buffer. It returns the number of samples actually read.</dd> 
<dt>stopread</dt> 
<dd>Do what needs to be done when it has finished reading.</dd> 
<dt>startwrite</dt> 
<dd>Set up the format parameters, maybe write out a data header and any other preliminaries for writing the format.</dd> 
<dt>write</dt> 
<dd>Given a buffer and a length, copy that many samples out of the buffer, convert them from signed longs to the appropriate data and write them to the file. If it can't write out all the samples, it will return a lesser number of samples.</dd> 
<dt>stopwrite</dt> 
<dd>Typically, fix up the file header or whatever else needs to be done.</dd>
</dl> <h2>EFFECTS</h2>
<p>Each effect runs with one input and one output stream. An effect's implementation comprises six functions that may be called according to the following flow diagram:</p>

<pre>LOOP (invocations with different parameters)
  getopts
  LOOP (invocations with the same parameters)
    LOOP (channels)
      start
    LOOP (while there is input audio to process)
      LOOP (channels)
        flow
    LOOP (while there is output audio to generate)
      LOOP (channels)
        drain
    LOOP (channels)
      stop
  kill

</pre><p>Functions that an effect does not need can be NULL. An effect that is marked `MCHAN' does not use the LOOP (channels) lines and must perform multiple channel processing inside the affected functions. Multiple effect instances may be processed in parallel.</p><dl> 
<dt>getopts</dt> 
<dd>is called with a character string argument list for the effect.</dd> 
<dt>start</dt> 
<dd>is called with the signal parameters for the input and output streams.</dd> 
<dt>flow</dt> 
<dd>is called with input and output data buffers, and (by reference) the input and output data buffer sizes. It processes the input buffer into the output buffer, and sets the size variables to the numbers of samples actually processed. It is under no obligation to read from the input buffer or write to the output buffer during the same call. If the call returns <b>SOX_EOF</b>, this means that the effect will not read any more data and can be used to switch to drain mode sooner.</dd> 
<dt>drain</dt> 
<dd>is called when there are no more input data samples. If the effect wishes to generate more data samples, it copies the generated data into the given buffer and returns the number of samples generated. If it fills the buffer, it will be called again; The <b>echo</b> effect uses this to fade away.</dd> 
<dt>stop</dt> 
<dd>is called when there are no more input samples and no more output samples to process. It is typically used to close or free resources such as memory and temporary files that were allocated during <i>start</i>. See <b>echo.c</b> for an example.</dd> 
<dt>kill</dt> 
<dd>is called to allow resources allocated by <i>getopts</i> to be released. See <b>pad.c</b> for an example.</dd>
</dl> <h2>LINKING</h2>
<p>How you link against libsox_ng depends on how SoX was built on your system. For a static build, just link against the library. For a dynamic build, use <b>libtool</b> to link with the correct linker flags. See the <b>libtool</b> manual for details; basically, you use it like this:</p>

<pre>   libtool --mode=link gcc -o prog /path/to/libsox_ng.la

</pre> <h2>COPYRIGHT</h2>
<p>Copyright 1991-2015 Lance Norskog, Chris Bagwell and sundry contributors.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License version 2 as published by the Free Software Foundation.</p>
<p>This library is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>AUTHORS</h2>
<p>The many authors and contributors are listed in the README file that is distributed with the source code.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sox_ng/">sox_ng</a></b>(1), <b><a href="/docs/linux/man/7-soxformat_ng/">soxformat_ng</a></b>(7), <b>src/example*.c</b> in the SoX source distribution.</p>
