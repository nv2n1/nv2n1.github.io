---

title: "wavpack(1)"
name: "wavpack"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wavpack/"
description: "wavpack – encode audio files to wavpack"
---

<p><code>wavpack</code> – encode audio files to wavpack</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wavpack</code></td> <td>[<code>-options</code>] [<code>-o</code> <var>output</var>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>wavpack</code> encodes the specified source files into WavPack files. The source files may be any of the file format types listed below, and the audio data may be either uncompressed PCM or DSD, depending on the format. Raw audio may also be specified (see <code>--raw-pcm</code>).</p>
<p>Unless overridden with the <code>-o</code> option, the output filename will be the source filename with the filename extension replaced by “.wv”. Multiple input files may be specified, resulting in multiple WavPack files, and in that case <code>-o</code> may be used to specify an alternate target directory. A filename of “-” specifies stdin or stdout.</p>
<p>When transcoding from existing WavPack files, all tags are copied, and may be modified with additional args; unless an alternate output file or directory is specified, the source files are safely overwritten.</p>
<p>On multicore machines <code>wavpack</code> will attempt to use several threads to speed up the operation, often significantly. This does not apply to the hybrid mode (except with multichannel files). To force single-threaded operation use the <code>--no-threads</code> option, or use the <code>--threads</code> option to fine-tune the number of threads utilized.</p> <h3>INPUT FORMATS</h3>
<ul> <li>Microsoft RIFF, extension “.wav”, including BWF and RF64 variants</li> <li>WavPack, extension “.wv”, transcode operation, tags copied</li> <li>Apple AIFF, extension “.aif”</li> <li>Apple Core Audio, extension “.caf”</li> <li>Sony Wave64, extension “.w64”</li> <li>Philips DSDIFF, extension “.dff”</li> <li>Sony DSD Stream, extension “.dsf”</li>
</ul> <h3>OPTIONS</h3>
<dl> 
<dt><code>-a</code></dt> 
<dd>Adobe Audition (CoolEdit) mode for 32-bit floats</dd> 
<dt><code>--allow-huge-tags</code></dt> 
<dd>Allow tag data up to 16 MB. Embedding &gt; 1 MB is not recommended for portable devices and may not work with some programs, including older WavPack versions.</dd> 
<dt><code>-b</code><var>n</var></dt> 
<dd>Enable hybrid compression, <var>n</var> = 2.0 to 23.9 bits/sample, or <var>n</var> = 24-9600 kbits/second (kbps). If this option is specified <i>without</i> the <code>-c</code> option, then the operation is lossy. The hybrid mode is not applicable to DSD audio (only PCM).</dd> 
<dt><code>--blocksize=</code><var>n</var></dt> 
<dd>specify block size in samples (max = 131072 and min = 16 with <code>--merge-blocks</code>, otherwise 128)</dd> 
<dt><code>-c</code></dt> 
<dd>Create correction file (.wvc) for hybrid mode resulting in 2-file lossless compression. The bitrate is specified with the <code>-b</code><var>n</var> option.</dd> 
<dt><code>-cc</code></dt> 
<dd>maximum hybrid compression (hurts lossy quality &amp; decode speed)</dd> 
<dt><code>-c</code><var>n</var></dt> 
<dd>Enable hybrid lossless (i.e., 2-file) compression, <var>n</var> = 2.0 to 23.9 bits/sample, or <var>n</var> = 24-9600 kbits/second (kbps). This is a shortcut combining the <code>-b</code><var>n</var> and <code>-c</code> options. The hybrid mode is not applicable to DSD audio (only PCM).</dd> 
<dt><code>--channel-order=</code><var>list</var></dt> 
<dd>Specify comma separated channel order if not the Microsoft standard, which is FL,FR,FC,LFE,BL,BR,FLC,FRC,BC,SL,SR,TC,TFL,TFC,TFR,TBL,TBC,TBR; specify “...” to indicate that channels are not assigned to specific speakers, or terminate list with “...” to indicate that any channels beyond those specified are unassigned.</dd> 
<dt><code>--cross-decorr</code></dt> 
<dd>Use cross-channel correlation in hybrid mode. On by default in lossless mode and with the <code>-cc</code> option.</dd> 
<dt><code>-d</code></dt> 
<dd>delete source file if successful; <b>use with caution!</b></dd> 
<dt><code>-f</code></dt> 
<dd>fast mode; introduces a compromise in compression ratio</dd> 
<dt><code>--force-even-byte-depth</code></dt> 
<dd>Round the bit depth specified in the source file up to the next whole byte (e.g., 20-bit is rounded up to 24-bit) to handle cases where the value specified is not correct (i.e., padding bits are non-zero).</dd> 
<dt><code>-g</code></dt> 
<dd>general/normal mode, cancels previously specified -f and -h options</dd> 
<dt><code>-h</code></dt> 
<dd>high quality; better compression ratio, but slightly slower</dd> 
<dt><code>-hh</code></dt> 
<dd>very high quality; best compression, but slowest; not recommended on vintage playback devices</dd> 
<dt><code>--help</code></dt> 
<dd>display extended help</dd> 
<dt><code>-i</code></dt> 
<dd>Ignore length in wav header and allow WAV files greater than 4 GB. This will attempt to fix the WAV header stored in the WavPack file; combine with <code>-r</code> to create a fresh header instead.</dd> 
<dt><code>--import-id3</code></dt> 
<dd>import applicable tag items from an ID3v2.3 or ID3v2.4 tag present in DSF and other files into the APEv2 tag. If there are &gt; 1 MB cover images present, add <code>--allow-huge-tags</code> to include them, and <code>-r</code> if you do not want large images appearing twice in the WavPack file, although this will remove the entire original ID3v2 tag.</dd> 
<dt><code>-j</code><var>n</var></dt> 
<dd>joint-stereo override (0 = left/right, 1 = mid/side)</dd> 
<dt><code>-m</code></dt> 
<dd>compute &amp; store MD5 signature of raw audio data</dd> 
<dt><code>--merge-blocks</code></dt> 
<dd>merge consecutive blocks with equal redundancy (used with <code>--blocksize</code> option and is useful for files generated by the lossyWAV program or decoded HDCD files)</dd> 
<dt><code>-n</code></dt> 
<dd>calculate average and peak quantization noise (hybrid only, reference fullscale sine)</dd> 
<dt><code>--no-overwrite</code></dt> 
<dd>Never overwrite, nor ask to overwrite, an existing file. This is handy for resuming a cancelled batch operation and obviously cannot be mixed with the <code>-y</code> option.</dd> 
<dt><code>--no-threads</code></dt> 
<dd>force single-threaded operation, equivalent to <code>--threads=1</code></dd> 
<dt><code>--no-utf8-convert</code></dt> 
<dd>Don't recode passed tags from local encoding to UTF-8, assume they are in UTF-8 already.</dd> 
<dt><code>-o</code> <var>outfile</var></dt> 
<dd>Specify an output filename for a single source file or a target directory (must already exist) for multiple files.</dd> 
<dt><code>--optimize-int32</code></dt> 
<dd>New optimization targeting 32-bit integer audio files that were originally sourced from 32-bit float audio. Can improve compression by 10%, but is only applicable in lossless modes. Resulting files will only decode with 24-bit resolution on older decoders (i.e., technically lossy).</dd> 
<dt><code>--pair-unassigned-chans</code></dt> 
<dd>encode unassigned channels into stereo pairs</dd> 
<dt><code>--pre-quantize=</code><var>bits</var></dt> 
<dd>pre-quantize samples to <var>bits</var> depth BEFORE encoding and MD5 calculation (common use would be <code>--pre-quantize=20</code> for 24-bit or float material recorded with typical converters)</dd> 
<dt><code>-q</code></dt> 
<dd>quiet (keep console output to a minimum)</dd> 
<dt><code>-r</code></dt> 
<dd>parse headers to determine audio format and length but do not store the headers in the resulting WavPack file (a minimum header will be generated by <code>wvunpack</code>, but some non-audio metadata might be lost)</dd> 
<dt><code>--raw-pcm</code></dt> 
<dd>input data is raw pcm (44,100 Hz, 16-bit, 2-channels)</dd> 
<dt><code>--raw-pcm=</code><var>sr</var>,<var>bits</var>[f|s|u],<var>chans</var>,[le|be]</dt> 
<dd>Input data is raw pcm with specified sample-rate, bit-depth (float, unsigned, signed), number of channels, and endianness. Defaulted parameters may be omitted, specify <var>bits</var>=1 for DSD.</dd> 
<dt><code>--raw-pcm-skip=</code><var>begin</var>[,<var>end</var>]</dt> 
<dd>skip <var>begin</var> bytes before encoding raw PCM (header) and skip <var>end</var> bytes at the EOF (trailer)</dd> 
<dt><code>-s</code><var>n</var></dt> 
<dd>Override default hybrid mode noise shaping where <var>n</var> is a float value between -1.0 and 1.0. Negative values move noise lower in freq, positive values move noise higher in freq; use 0 for no shaping (white noise).</dd> 
<dt><code>-t</code></dt> 
<dd>Copy input file's time stamp to output files.</dd> 
<dt><code>--threads=</code><var>n</var></dt> 
<dd>Enable (or disable) multithreaded operation with <var>n=1</var> (no threading) to <var>n=12</var> (max threads). Significantly improves the speed of lossless compression on multicore CPUs. In the hybrid modes, only multichannel files can utilize multithreading. Omitting the parameter will select an optimum number of threads.</dd> 
<dt><code>--use-dns</code></dt> 
<dd>force use of dynamic noise shaping (hybrid mode only)</dd> 
<dt><code>-v</code></dt> 
<dd>verify output file integrity after write (not for piped output)</dd> 
<dt><code>--version</code></dt> 
<dd>write program version to stdout</dd> 
<dt><code>-w</code> <code>-Encoder</code></dt> 
<dd>write encoder metadata to APEv2 tag (e.g., “Encoder=WavPack 5.8.0”)</dd> 
<dt><code>-w</code> <code>-Settings</code></dt> 
<dd>write user settings metadata to APEv2 tag (e.g., “Settings=-hb384cx3”)</dd> 
<dt><code>-w</code> “<var>Field</var>=<var>Value</var>”</dt> 
<dd>write the specified text metadata to APEv2 tag</dd> 
<dt><code>-w</code> “<var>Field</var>=@<var>file.ext</var>”</dt> 
<dd>Write specified text metadata from file to APEv2 tag; normally used for embedded cuesheets and logs (field names “Cuesheet” and “Log”).</dd> 
<dt><code>--write-binary-tag</code> “<var>Field</var>=@<var>file.ext</var>”</dt> 
<dd>Write the specified binary metadata file to APEv2 tag; normally used for cover art with the field name “Cover Art (Front)”.</dd> 
<dt><code>-x[</code><var>n</var>]</dt> 
<dd>extra encode processing, n = 0 to 6, default=1; -x0 for no extra processing, -x1 to -x3 to choose best of predefined filters, -x4 to -x6 to generate custom filters (very slow!)</dd> 
<dt><code>-y</code></dt> 
<dd>yes to all warnings; <b>use with caution!</b></dd> 
<dt><code>-z[</code><var>n</var>]</dt> 
<dd>don't set (n=0 or omitted) or set (n=1) console title to indicate progress (leaves &quot;WavPack Completed&quot;)</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wvgain/">wvgain</a>(1), wvtag(1), <a href="/docs/linux/man/1-wvunpack/">wvunpack</a>(1), <a href="www.wavpack.com">www.wavpack.com</a></p> <h2>AUTHORS</h2>
<p>David Bryant &lt;<a href="mailto:david@wavpack.com">david@wavpack.com</a>&gt; <br/> Sebastian Dröge &lt;<a href="mailto:slomo@debian.org">slomo@debian.org</a>&gt; <br/> Jan Starý &lt;<a href="mailto:hans@stare.cz">hans@stare.cz</a>&gt;</p>
