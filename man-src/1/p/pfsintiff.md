---
title: "pfsintiff(1)"
name: "pfsintiff"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsintiff/"
description: "pfsintiff – Load images or frames in several variants of TIFF format (both LDR and HDR)"
---

<p>pfsintiff – Load images or frames in several variants of TIFF format (both LDR and HDR)</p> <h2>SYNOPSIS</h2>
<pre><code>pfsintiff (&lt;file&gt; [--linear] [--frames &lt;range&gt;] [--skip-missing]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p><i>pfsintiff</i> command loads images in TIFF format and writes <i>pfs</i> stream to the Standard Output. The <i>pfs</i> stream is usually piped to another program for further processing. To detect the format automatically based on the extension, use <i>pfsin</i> command.</p>
<p>Both the standard LDR tiff and extended HDR (logLuv encoding http://www.anyhere.com/gward/pixformat/tiffluv.html); Note that both LDR and HDR tiff files provide photometric data (ie linearly related to luminance). The 'LUMINANCE' tag is set to 'RELATIVE', also the '--linear' switch is ignored.</p>
<p>To read images from standard input use a single dash '-' instead of filename. The images are read until EOF is reached.</p>
<p>Each file can contain a %d pattern, which is substituted with frame numbers. The pattern has the same syntax as C <i>printf</i> command. For example, you can use %04d to make the frame number four digit with proceedings zeros. You can select the frames using the following options (the options must be always given after the file name):</p>

<dl> 
<dt><b>--frames &lt;range&gt;</b></dt> 
<dd>Range is given in mathlab / octave format: <p><b>startframe:step:endframe</b></p> <p>Frame numbers start with <b>startframe</b> (default 0), are increased by <b>step</b> (default 1) and stop at <b>endframe</b> You can skip one of those values, for example <i>1:100</i> for frames 1,2,...,100 and <i>0:2:</i> for frame 0,2,4,... up to the last file that exists.</p>  </dd> 
<dt><b>--skip-missing</b></dt> 
<dd>Skip up to ten frames in a row if corresponding files are missing. Otherwise the program stops reading sequence at the first file that does not exists. This switch does not apply to the first frame in a sequence. This switch can be useful if there is a rendered animation where some of the frame has not been generated.  </dd> 
<dt><b>--linear</b></dt> 
<dd>Ignored for compatibility with <i>pfsinppm</i>.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsintiff frame%04d.tif --frames 0:10 | pfsview</dt> 
<dd> <p>Read frames from files frame0000.tif, frame0001.tif, ..., frame0010.tif and show them using pfsview.</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1), <b>pfsout</b>(1)</p>
