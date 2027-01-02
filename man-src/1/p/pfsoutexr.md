---
title: "pfsoutexr(1)"
name: "pfsoutexr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsoutexr/"
description: "pfsoutexr – Write images or frames in OpenEXR format"
---

<p>pfsoutexr – Write images or frames in OpenEXR format</p> <h2>SYNOPSIS</h2>
<pre><code>pfsoutexr [--compression &lt;method&gt;] [--float32] [--clamp-halfmax] (&lt;file&gt; [--frames &lt;range&gt;]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to write frames in OpenEXR format. Source pfs frames should be piped to the Standard Input. This command can write arbitrary channels to OpenEXR as 32-bit floating point numbers. However, color channels are converted to 16-bit half-float format by default unless <b>--float32</b> option is specified.</p>
<p>All tags from pfs stream are stored in an OpenEXR file as String attributes. Tags assigned to channels are stored in the format &lt;channel_name&gt;:&lt;tag_name&gt;, so that pfsinexr can later restore tags in the appropriate channels.</p>
<p>The depth channel <i>DEPTH</i> is renamed to <i>Z</i> to keep compatibility with <b>pfsinexr</b>. If the luminance is absolute (tag <i>LUMINANCE</i> set to <i>ABSOLUTE</i>), <i>WhiteLuminance</i> attribute in OpenEXR file is set to 1.</p>
<p>Details on the format of the pattern file names, which are used for saving multiple frames, can be found in the manual page of pfsoutppm.</p>

<dl> 
<dt><b>--compression &lt;method&gt;, -c &lt;method&gt;</b></dt> 
<dd>Use one the the available compression methods: <p><b>NO</b> - no compression</p> <p><b>RLE</b> - run length encoding</p> <p><b>ZIPS</b> - zlib compression, one scan line at a time</p> <p><b>ZIP</b> - zlib compression, in blocks of 16 scan lines</p> <p><b>PIZ</b> - piz-based wavelet compression (default)</p> <p><b>PXR24</b> - lossy 24-bit float compression</p>  </dd> 
<dt><b>--float32, -3</b></dt> 
<dd>If this option is specified, color channels are stored as 32-bit floating point numbers instead of 16-bit half-floats. In most cases half-float numbers offer sufficient precision so this the default behavior. Note that storing color channels in 32-bit format makes resulting files very large.  </dd> 
<dt><b>--clamp-halfmax, -p</b></dt> 
<dd>The maximum value that can be stored in OpenEXR file is limited to 65504 if 16-bit HALF float is used (color channels are stored by default in this format unless <b>--float32</b> switch is specified). If the luminance data is calibrated in absolute values (cd/m^2), pixel values can easily exceed 65504. To avoid clamping large pixel values, pfsoutexr rescales data to the range that is valid for 16-bit HALF float format and the scale factor used for rescaling is stored in OpenEXR file as OpenEXR standard attribute <i>WhiteLuminance</i>, so that pfsinexr can later restore the absolute values. Use the option <b>--clamp-halfmax</b> to disable this behavior and clamp half-float values instead.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin memorial.hdr | pfsoutexr memorial.exr</dt> 
<dd> <p>Converts from one HDR format to another</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsout</b>(1) <b>pfsoutppm</b>(1) <b>pfsinexr</b>(1)</p> <h2>BUGS</h2>
<p>pfsinexr and pfsoutexr can not take stdin / stdout as an input/output (dash '-' instead of file name).</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
