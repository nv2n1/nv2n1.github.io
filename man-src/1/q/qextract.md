---
title: "qextract(1)"
name: "qextract"
section: "1"
letter: "q"
url: "/docs/linux/man/1-qextract/"
description: "qextract – Extract an wriions from FITS files"
---

<p>qextract – Extract an wriions from FITS files</p> <h2>SYNOPSIS</h2>
<pre><code>qextract &lt;in&gt; &lt;extension&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>qextract</b> reads a FITS file with many extensions, and writes the desired extension in a new FITS file. qextract supports FITS images, ASCII and BINARY tables.</p> <h2>OPTIONS</h2>
<dl> 
<dt>none</dt> 

</dl> <h2>SEE ALSO</h2>
<p><b>dtfits</b></p> <h2>FILES</h2>
<p>Files shall all comply with FITS format. The produced file is named &quot;ext#.xxx&quot; where # is the number of the requested extension and xxx is fits if the extension is a FITS image and TFITS if the extension is a TFITS table.</p>
