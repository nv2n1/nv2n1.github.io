---
title: "pfstmo_mai11(1)"
name: "pfstmo_mai11"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pfstmo_mai11/"
description: "pfstmo_mai11 – Tone-mapping for backward-compatible compression"
---

<p>pfstmo_mai11 – Tone-mapping for backward-compatible compression</p> <h2>SYNOPSIS</h2>
<pre><code>pfstmo_mai11 [--verbose][--quiet] [--help]</code></pre><h2>DESCRIPTION</h2>
<p>This is a tone-mapping operator that is optimized to give the best performance for images or video that are encoded using a backward-compatible compression, such as HDR-JPEG, or HDR-MPEG. The images produced by this operator do not need to be visually pleasing. The details on the operator can be found in:</p>
<dl> 
 
<dd>Mai, Z., Mansour, H., Mantiuk, R., Nasiopoulos, P., Ward, R., &amp; Heidrich, W.</dd> 
 
<dd>Optimizing a tone curve for backward-compatible high dynamic range image and video compression.</dd>
</dl>
<p>If you find this TMO useful in your research project, please cite the paper above.</p>
<p>The result of this TMO does not require gamma correction.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--verbose</b>, <b>-v</b></dt> 
<dd>Print additional information during program execution.</dd> 
<dt><b>--quiet</b>, <b>-q</b></dt> 
<dd>Do not display progress report.</dd> 
<dt><b>--help</b>, <b>-h</b></dt> 
<dd>Print list of commandline options.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt>pfsin memorial.hdr | pfstmo_mai11 | pfsout memorial_to_encode.png</dt> 

<dd>Tone map memorial image and store the result in the PNG format.</dd></dl> <h2>SEE ALSO</h2>
<p><b>pfsin</b>(1) <b>pfsout</b>(1) <b>pfsview</b>(1)</p> <h2>BUGS</h2>
<p>Please report bugs and comments to the pfstools discussion group (http://groups.google.com/group/pfstools).</p>
