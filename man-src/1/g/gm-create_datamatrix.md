---
title: "gm-create_datamatrix(1)"
name: "gm-create_datamatrix"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gm-create_datamatrix/"
description: "gm-create_datamatrix – create a datamatrix QR code from within GNUmed"
---

<p><b>gm-create_datamatrix</b> - create a datamatrix QR code from within GNUmed</p>

 <h2>SYNOPSIS</h2>
<pre><code>gm-create_datamatrix &lt;input file&gt; &lt;output file&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>gm-create_datamatrix</b> is a helper script which GNUmed uses to create a datamatrix QR code for a given text file. For doing so it needs &quot;dmtx-utils&quot; or &quot;iec16022&quot; to be installed.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>input file</b></dt> 
<dd>The text file to create a datamatrix QR code from.</dd> 
<dt><b>output file</b></dt> 
<dd>The file into which to store the generated datamatrix QR code.   </dd>
</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b><a href="/docs/linux/man/1-dmtxwrite/">dmtxwrite</a>(1)</b></dt> 
 
<dt><b><a href="/docs/linux/man/1-iec16022/">iec16022</a>(1)</b></dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Karsten Hilbert &lt;karsten.hilbert@gmx.net&gt; for the Debian GNU/Linux system (but may be used by others).</p>
