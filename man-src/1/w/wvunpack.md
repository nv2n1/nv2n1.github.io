---

title: "wvunpack(1)"
name: "wvunpack"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wvunpack/"
description: "wvunpack – decode wavpack encoded files"
---

<p><code>wvunpack</code> – decode wavpack encoded files</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>wvunpack</code></td> <td>[<code>-options</code>] [<code>-o</code> <var>output</var>] <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>wvunpack</code> decodes WavPack files back to their original uncompressed form. Unless overridden with the <code>-o</code> switch, the output filename will be the source filename with the original file extension replacing WavPack's “.wv” extension. It is also possible to output raw audio without headers using the <code>--raw</code> option. Multiple WavPack input files may be specified resulting in multiple output files, and in that case <code>-o</code> may be used to specify an alternate target directory. A filename of “-” specifies stdin or stdout. It is also possible to export to one of the alternate file formats below, but in that case the information in the original headers and trailers will be lost, even if the alternate format is the same as the source format. WavPack files are generally created with the <code>wavpack</code> program.</p>
<p>If multiple input files are specified with piped output (“-o -”), then the output from all the files is concatenated. This can be utilized as an easy way to concatenate WavPack files (assuming the output is subsequently piped into <code>wavpack</code>), but only makes sense with raw output (<code>--raw</code>) to avoid headers being interleaved with the audio data.</p>
<p>On multicore machines <code>wvunpack</code> will attempt to use multiple threads to speed up the operation, often by 3x or more. To force single-threaded operation use the <code>--no-threads</code> option, or use the <code>--threads</code> option to fine-tune the number of threads utilized.</p> <h3>OUTPUT FORMATS</h3>
<ul> <li>Microsoft RIFF (“.wav”), force with <code>--wav</code>, creates RF64 if &gt; 4 GB</li> <li>Sony Wave64 (“.w64”), force with <code>--w64</code></li> <li>Apple AIFF (“.aif”), force with <code>--aif</code> or <code>--aif-le</code></li> <li>Apple Core Audio (“.caf”), force with <code>--caf-be</code> or <code>--caf-le</code></li> <li>Raw PCM or DSD (“.raw”), force with <code>-r</code> or <code>--raw</code></li> <li>Philips DSDIFF (“.dff”), force with <code>--dsdiff</code> or <code>--dff</code></li> <li>Sony DSD Stream (“.dsf”), force with <code>--dsf</code></li>
</ul> <h3>OPTIONS</h3>
<dl> 
<dt><code>--aif</code>, <code>--aif-le</code></dt> 
<dd>force output to Apple AIFF (or AIFF-C/sowt), extension “.aif”</dd> 
<dt><code>-b</code></dt> 
<dd>blindly decode all stream blocks and ignore length info</dd> 
<dt><code>-c</code></dt> 
<dd>do not decode audio but instead just extract cuesheet stored in APEv2 tag to stdout (equivalent to <code>-x</code> “cuesheet”)</dd> 
<dt><code>-cc</code></dt> 
<dd>extract cuesheet stored in APEv2 tag to source-name.cue file in same directory as decoded audio file (equivalent to <code>-xx</code> “cuesheet=%a.cue”)</dd> 
<dt><code>--caf-be</code>, <code>--caf-le</code></dt> 
<dd>force output to big-endian or little-endian Core Audio, extension “.caf”</dd> 
<dt><code>-d</code></dt> 
<dd>delete source file if successful; <b>use with caution!</b></dd> 
<dt><code>--dff</code>, <code>--dsdiff</code></dt> 
<dd>force output to Philips DSDIFF, DSD audio source only, extension “.dff”</dd> 
<dt><code>--dsf</code></dt> 
<dd>force output to Sony DSF, DSD audio source only, extension “.dsf”</dd> 
<dt><code>-f</code></dt> 
<dd>do not decode audio but simply display summary information about WavPack file to stdout in a machine-parsable format (see doc/wavpack_doc.html or cli/wvunpack.c for details)</dd> 
<dt><code>--help</code></dt> 
<dd>display extended help</dd> 
<dt><code>-i</code></dt> 
<dd>ignore .wvc file (forces hybrid lossy decompression)</dd> 
<dt><code>-m</code></dt> 
<dd>calculate and display MD5 signature; verify if lossless</dd> 
<dt><code>-n</code></dt> 
<dd>no audio decoding (use with <code>-xx</code> to extract tags only)</dd> 
<dt><code>--no-overwrite</code></dt> 
<dd>Never overwrite, nor ask to overwrite, an existing file. This is handy for resuming a cancelled batch operation and obviously cannot be mixed with the <code>-y</code> option.</dd> 
<dt><code>--normalize-floats</code></dt> 
<dd>normalize float audio to +/-1.0 if it isn't normalized already (rarely the case, but alters audio and fails MD5)</dd> 
<dt><code>--no-threads</code></dt> 
<dd>force single-threaded operation, equivalent to <code>--threads=1</code></dd> 
<dt><code>--no-utf8-convert</code></dt> 
<dd>leave extracted text tags in UTF-8 encoding during extraction or display</dd> 
<dt><code>-o</code> <var>OUTFILE</var></dt> 
<dd>specify output filename (only if single source file) or target directory (must already exist)</dd> 
<dt><code>-q</code></dt> 
<dd>quiet (keep console output to a minimum)</dd> 
<dt><code>-r</code>, <code>--raw</code></dt> 
<dd>force raw PCM or DSD audio decode by skipping headers &amp; trailers, results in source-name.raw</dd> 
<dt><code>--raw-pcm</code></dt> 
<dd>similar to <code>-r</code> and <code>--raw</code> above except that DSD audio will be converted to 24-bit PCM (8x decimation)</dd> 
<dt><code>-s</code></dt> 
<dd>do not decode audio but simply display summary information about WavPack file to stdout</dd> 
<dt><code>-ss</code></dt> 
<dd>do not decode audio but simply display summary and tag information about WavPack file to stdout</dd> 
<dt><code>--skip=[-][</code><var>sample</var>|<var>hh</var>:<var>mm</var>:<var>ss.ss</var>]</dt> 
<dd>start decoding at specified sample or time index, specifying a ‘-’ causes sample/time to be relative to EOF</dd> 
<dt><code>-t</code></dt> 
<dd>copy input file's time stamp to output file(s)</dd> 
<dt><code>--threads=</code><var>n</var></dt> 
<dd>Enable (or disable) multithreaded operation with <var>n=1</var> (no threading) to <var>n=12</var> (max threads). Significantly improves performance of all modes, including verify. Omitting the parameter will select an optimum number of threads.</dd> 
<dt><code>--until=[+|-][</code><var>sample</var>|<var>hh</var>:<var>mm</var>:<var>ss.ss</var>]</dt> 
<dd>stop decoding at specified sample or time index, specifying a ‘+’ causes sample/time to be relative to <code>--skip</code> point, specifying a ‘-’ causes sample/time to be relative to EOF</dd> 
<dt><code>-v</code></dt> 
<dd>verify source data only (no output file created)</dd> 
<dt><code>-vv</code></dt> 
<dd>quick verify (no output, version 5+ files only)</dd> 
<dt><code>--version</code></dt> 
<dd>write program version to stdout</dd> 
<dt><code>-w</code>, <code>--wav</code></dt> 
<dd>force output to Microsoft RIFF/RF64, extension “.wav”</dd> 
<dt><code>--w64</code></dt> 
<dd>force output to Sony Wave64, extension “.w64”</dd> 
<dt><code>-x</code> “<var>Field</var>”</dt> 
<dd>do not decode audio but instead just extract the specified tag field to stdout</dd> 
<dt><code>-xx</code> “<var>Field</var>[=<var>file</var>]”</dt> 
<dd>extract the specified tag field into a named file in the same directory as the decoded audio file; optional filename specification may contain ‘%a’ which is replaced with the audio file base name, ‘%t’ replaced with the tag field name (note: comes from data for binary tags) and ‘%e’ replaced with the extension from the binary tag source file (or “txt” for text tag).</dd> 
<dt><code>-y</code></dt> 
<dd>yes to overwrite warning; <b>use with caution!</b></dd> 
<dt><code>-z[</code><var>n</var>]</dt> 
<dd>don't set (n = 0 or omitted) or set (n = 1) console title to indicate progress (leaves &quot;WvUnpack Completed&quot;)</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-wavpack/">wavpack</a>(1), <a href="/docs/linux/man/1-wvgain/">wvgain</a>(1), wvtag(1), <a href="www.wavpack.com">www.wavpack.com</a></p> <h2>AUTHORS</h2>
<p>David Bryant &lt;<a href="mailto:david@wavpack.com">david@wavpack.com</a>&gt; <br/> Sebastian Dröge &lt;<a href="mailto:slomo@debian.org">slomo@debian.org</a>&gt; <br/> Jan Starý &lt;<a href="mailto:hans@stare.cz">hans@stare.cz</a>&gt;</p>
