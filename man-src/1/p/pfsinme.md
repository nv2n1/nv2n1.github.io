---
title: "pfsinme(1)"
name: "pfsinme"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfsinme/"
description: "pfsinme – Read image files containing multiple exposures to be merged into an HDR image"
---

<p>pfsinme – Read image files containing multiple exposures to be merged into an HDR image</p>
 <h2>SYNOPSIS</h2>
<pre><code>pfsinme &lt;file&gt; [&lt;file&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Use this program to read multiple exposure JPEG or RAW images. The output of this command should be piped to <i>pfshdrcalibrate</i> to recover a camera response or merge images into an HDR image.</p>
<p>All listed files must be the same type, that is mixing JPEG and RAW images is not allowed. You can use wildcards.</p>
<p>This command is a convenience wrapper for <i>jpeg2hdrgen</i>, <i>dcraw2hdrgen</i> and <i>pfsinhdrgen</i>, which skips the step of generating an <i>hdrgen</i> file</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt>pfsinme *.jpg | pfsrotate -r | pfshdrcalibrate -s response.m -v</dt> 
<dd> <p>Read all JPEG images in the current directory, rotate them and merge into an HDR image</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pfshdrcalibrate</b>(1) <b>jpeg2hdrgen</b>(1) <b>dcraw2hdrgen</b>(1) <b>pfsinhdrgen</b>(1)</p> <h2>BUGS</h2>
<p>The command cannot handle files with a space in the file name because of the pfsinhdrgen limitation.</p>
<p>Please report bugs and comments on implementation to the discussion group http://groups.google.com/group/pfstools</p>
