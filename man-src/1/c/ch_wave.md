---
title: "ch_wave(1)"
name: "ch_wave"
section: "1"
letter: "c"
url: "/docs/linux/man/1-ch_wave/"
description: "ch_wave – change/copy/combine waveform files"
---

<p><code>ch_wave</code> – change/copy/combine waveform files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ch_wave</code></td> <td>[<code>-h</code>] [<code>-itype</code> <var>file type</var>] [<code>-n</code> <var>channels</var>] [<code>-f</code> <var>sample rate</var>] [<code>-ibo</code> <var>byte order</var>] [<code>-iswap</code>] [<code>-istype</code> <var>sample type</var>] [<code>-c</code> <var>channel</var>] [<code>-start</code> <var>seconds</var>] [<code>-end</code> <var>seconds</var>] [<code>-from</code> <var>sample</var>] [<code>-to</code> <var>sample</var>] [<code>-o</code> <var>output file</var>] [<code>-otype</code> <var>file type</var>] [<code>-F</code> <var>sample rate</var>] [<code>-obo</code> <var>byte order</var>] [<code>-oswap</code>] [<code>-ostype</code> <var>sample type</var>] [<code>-scale</code> <var>factor</var>] [<code>-scaleN</code> <var>factor</var>] [<code>-lpfilter</code> <var>frequency</var>] [<code>-hpfilter</code> <var>frequency</var>] [<code>-forder</code> <var>order</var>] [<code>-fafter</code>] [<code>-info</code>] [<code>-add</code>] [<code>-pc</code> <var>LONGEST</var> | <var>FIRST</var>] [<code>-key</code> <var>keylab file</var>] [<code>-divide</code>] [<code>-ext</code> <var>file extension</var>] [<code>-extract</code> <var>file</var>] <var>input files ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>ch_wave</code> performs various operations on an input waveform file and writes it out to another file. Among other things, it can extract subsections or individual channels, resample, rescale, mix down channels, and perform simple filtering operations.</p>
<p>The following option flags are recognized:</p>
 <dl> 
<dt><code>-h</code></dt> 
<dd>Options help</dd> 
<dt><code>-itype</code> <var>file type</var></dt> 
<dd>Input file type (optional). If set to raw, this indicates that the input file does not have a header. While this can be used to specify file types other than raw, this is rarely used for other purposes as the file type of all the existing supported types can be determined automatically from the file's header. If the input file is unheadered, files are assumed to be shorts (16bit). Supported types are nist, est, esps, snd, riff, aiff, audlab, raw, ascii</dd> 
<dt><code>-n</code> <var>channels Number of channels in an unheadered input file</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>-f</code> <var>sample rate</var></dt> 
<dd>Sample rate in Hertz for an unheadered input file</dd> 
<dt><code>-ibo</code> <var>byte order</var></dt> 
<dd>Input byte order in an unheadered input file: possibliities are: MSB , LSB, native or nonnative. Suns, HP, SGI Mips, M68000 are MSB (big endian) Intel, Alpha, DEC Mips, Vax are LSB (little endian)</dd> 
<dt><code>-iswap</code></dt> 
<dd>Swap bytes. (For use on an unheadered input file)</dd> 
<dt><code>-istype</code> <var>sample type</var></dt> 
<dd>Sample type in an unheadered input file: short, alaw, mulaw, byte, ascii</dd> 
<dt><code>-c</code> <var>channel</var></dt> 
<dd>Select a single channel (starts from 0). Waveforms can have multiple channels. This option extracts a single channel for progcessing and discards the rest.</dd> 
<dt><code>-start</code> <var>seconds</var></dt> 
<dd>Extract sub-wave starting at this time, specified in seconds</dd> 
<dt><code>-end</code> <var>seconds</var></dt> 
<dd>Extract sub-wave ending at this time, specified in seconds</dd> 
<dt><code>-from</code> <var>sample</var></dt> 
<dd>Extract sub-wave starting at this sample point</dd> 
<dt><code>-to</code> <var>sample</var></dt> 
<dd>Extract sub-wave ending at this sample point</dd> 
<dt><code>-o</code> <var>output file</var></dt> 
<dd>Output filename. If not specified output is to stdout.</dd> 
<dt><code>-otype</code> <var>file type</var></dt> 
<dd>Output file type, (optional). If no type is Specified the type of the input file is assumed. Supported types are: nist, est, esps, snd, riff, aiff, audlab, raw, ascii</dd> 
<dt><code>-F</code> <var>sample rate</var></dt> 
<dd>Output sample rate in Hz. If this is different from the input sample rate, resampling will occur</dd> 
<dt><code>-obo</code> <var>byte order</var></dt> 
<dd>Output byte order: MSB, LSB, native, or nonnative. Suns, HP, SGI Mips, M68000 are MSB (big endian), Intel, Alpha, DEC Mips, Vax are LSB (little endian)</dd> 
<dt><code>-oswap</code></dt> 
<dd>Swap bytes when saving to output</dd> 
<dt><code>-ostype</code> <var>sample type</var></dt> 
<dd>Output sample type: short, alaw, mulaw, byte or ascii</dd> 
<dt><code>-scale</code> <var>factor</var></dt> 
<dd>Scaling factor. Increase or descrease the amplitude of the whole waveform by the factor given (relative to 1.0)</dd> 
<dt><code>-scaleN</code> <var>factor Scaling factor with normalization. The waveform is</var></dt> 
<dd>scaled to its maximum level, after which it is scaled by the factor given (relative to 1.0)</dd> 
<dt><code>-lpfilter</code> <var>frequency</var></dt> 
<dd>Low pass filter, with cutoff frequency in Hz Filtering is performed by a FIR filter which is built at run time. The order of the filter can be given by -forder. The default value is 199</dd> 
<dt><code>-hpfilter</code> <var>frequency</var></dt> 
<dd>High pass filter, with cutoff frequency in Hz Filtering is performed by a FIR filter which is built at run time. The order of the filter can be given by -forder. The default value is 199.</dd> 
<dt><code>-forder</code> <var>order</var></dt> 
<dd>Order of FIR filter used for lpfilter and hpfilter. This must be ODD. Sensible values range from 19 (quick but with a shallow rolloff) to 199 (slow but with a steep rolloff). The default is 199.</dd> 
<dt><code>-fafter</code></dt> 
<dd>Do filtering after other operations such as resampling (default : filter before other operations)</dd> 
<dt><code>-info</code></dt> 
<dd>Print information about file and header. This option gives useful information such as file length, sampling rate, number of channels etc No output is produced</dd> 
<dt><code>-add</code></dt> 
<dd>A new single channel waveform is created by adding the corresponding sample points of each input waveform</dd> 
<dt><code>-pc</code> <var>LONGEST</var> | <var>FIRST</var></dt> 
<dd>Combine input waveforms to form a single multichannel waveform. The argument to this option controls how long the new waveform should be. If the option is LONGEST, the output wave if the length of the longest input wave and shorter waves are padded with zeros at the end. If the option is FIRST, the length of the new waveform is the length of the first file on the command line, and subsequent waves are padded or cut to this length</dd> 
<dt><code>-key</code> <var>keylab file</var></dt> 
<dd>Label file designating subsections, for use with <code>-divide.</code> The KEYLAB file is a label file which specifies where chunks (such as individual sentences) in a waveform begin and end. See section on wave extraction.</dd> 
<dt><code>-divide</code></dt> 
<dd>Divide a single input waveform into multiple output waveforms. Each output waveform is extracted from the input waveform by using the KEYLAB file, which specifies the start and stop times for each chunk. The output files are named according to the filename in the KEYLAB file, with extension given by -ext. See section on wave extraction</dd> 
<dt><code>-ext</code> <var>file extension</var></dt> 
<dd>File extension for divided waveforms</dd> 
<dt><code>-extract</code> <var>file</var></dt> 
<dd>Used in conjunction with -key to extract a single section of waveform from the input waveform. The argument is the name of a file given in the file column of the KEYLAB file.</dd>
</dl>   <h2>SEE ALSO</h2>
<p>ch_track(1) ch_utt(1) na_record(1) na_play(1)</p>
