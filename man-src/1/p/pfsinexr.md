---
title: "pfsinexr(1)"
name: "pfsinexr"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinexr/"
description: "pfsinexr – Load images or frames in OpenEXR format"
---

<p>pfsinexr – Load images or frames in OpenEXR format</p> <h2>SYNOPSIS</h2>
<pre><code>pfsinexr [--keep-rgb] (&lt;file&gt; [--frames &lt;range&gt;] [--skip-missing]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to read frames in OpenEXR format. The frames are converted to pfs stream and send to the standard output. This command can read arbitrary channels from OpenEXR files; color channels XYZ are however specially handled (see option <i>keep-rgb</i>).</p>
<p>pfsinexr reads also all string attributes from OpenEXR file and write them as tags in pfs stream. Attributes of other types are ignored. If attribute name contains a colon (:), the part before colon is treated as a channel name and the attribute is assigned to that channel (similar notation as command line argument of pfstag program).</p>
<p>pfsinexr recognizes OpenEXR standard attribute <i>WhiteLuminance</i> and multiplies the data by that value to get absolute luminance values (see also <b>--fix-halfmax</b> switch in pfsoutexr). Additionally the tag <i>LUMINANCE</i> is set to <i>ABSOLUTE</i> unless OpenEXR files contains attribute <i>LUMINANCE</i> set to semething else. That is the channel <i>Y</i> is assumed to represent absolute luminance levels in cd/m^2.</p>
<p>If an OpenEXR file contains 'Z' channel, it is renamed to 'DEPTH' to avoid conflict with the Z color channel for the XYZ color space.</p>
<p>Details on the format of the pattern file names, which are used for reading multiple frames, can be found in the manual page of pfsinppm.</p>
<p>To automatically recognize a file format from the extension, use <i>pfsin</i> command instead.</p>

<dl> 
<dt><b>--keep-rgb</b></dt> 
<dd>By default, color channels R, G and B from an OpenEXR file are converted to XYZ color space, which is suggested format for color data in pfs. When <i>keep-rgb</i> option is specified, color channels RGB are stored as they are without any conversion.  </dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin memorial.exr | pfsout memorial.hdr</dt> 
<dd> <p>Converts from one HDR format to another</p>  </dd>
</dl> <h2>BUGS</h2>
<p>pfsinexr and pfsoutexr can not take stdin / stdout as an input/output (dash '-' instead of file name).</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsinppm</b>(1) <b>pfsoutexr</b>(1)</p>
