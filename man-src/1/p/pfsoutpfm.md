---
title: "pfsoutpfm(1)"
name: "pfsoutpfm"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsoutpfm/"
description: "pfsoutpfm – Write images or frames in OpenEXR format"
---

<p>pfsoutpfm – Write images or frames in OpenEXR format</p> <h2>SYNOPSIS</h2>
<pre><code>pfsoutpfm (&lt;file&gt; [--frames &lt;range&gt;]) [&lt;file&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Use this command to write frames in PFM format. PFM format is used for HDR Shop plug-ins and is also supported by some recent versions of NetPBM package (pamtopfm and pfmtopam commands). Source pfs frames should be piped to the Standard Input. This command can handle both color (XYZ channels) and grayscale (Y channel) images.</p>
<p>Details on the format of the pattern file names, which are used for saving multiple frames, can be found in the manual page of pfsoutppm.</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt> <br/> pfsin memorial.hdr | pfsoutpfm memorial.pfm</dt> 
<dd> <p>Converts from one HDR format to another</p> </dd> 
<dt> <br/> pfsin memorial.hdr | pfsextractchannels Y | pfsoutpfm memorial.pfm</dt> 
<dd> <p>Stores memorial image as a grayscale PFM file.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfsout</b>(1) <b>pfsoutppm</b>(1) <b>pfsinpfm</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
