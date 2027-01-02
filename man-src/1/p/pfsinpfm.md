---
title: "pfsinpfm(1)"
name: "pfsinpfm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinpfm/"
description: "pfsinpfm – Load images or frames in PFM format"
---

<p>pfsinpfm – Load images or frames in PFM format</p> <h2>SYNOPSIS</h2>
<pre><code>pfsinpfm (&lt;file&gt; [--frames &lt;range&gt;] [--skip-missing]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to read frames in PFM format. PFM format is used for HDR Shop plug-ins and is also supported by some recent versions of NetPBM package (pamtopfm and pfmtopam commands). The frames are converted to pfs stream and send to the Standard Output. This command can handle both color and gray-scale images.</p>
<p>Details on the format of the pattern file names, which are used for reading multiple frames, can be found in the manual page of pfsinppm.</p>
<p>To automatically recognize a file format from the extension, use <i>pfsin</i> command instead.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin memorial.pfm | pfsout memorial.hdr</dt> 
<dd> <p>Converts from one HDR format to another</p>  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsinppm</b>(1) <b>pfsoutpfm</b>(1)</p>
