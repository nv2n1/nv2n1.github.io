---
title: "dmg2img(1)"
name: "dmg2img"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dmg2img/"
description: "dmg2img – convert compressed dmg to standard (hfsplus) image disk files"
---

<p>dmg2img – convert compressed dmg to standard (hfsplus) image disk files</p> <h2>SYNOPSIS</h2>
<p>dmg2img [-s] [-v] [-V] [-d] &lt;input.dmg&gt; [&lt;output.img&gt;]</p><p>dmg2img [-s] [-v] [-V] [-d] -i &lt;input.dmg&gt; -o &lt;output.img&gt;</p><h2>DESCRIPTION</h2>
<p><b>dmg2img</b> is an Apple's compressed dmg to standard (hfsplus) image disk file conversion tool.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Path to the input .dmg file.</dd> 
<dt><b>-s</b></dt> 
<dd>Silent operation</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation Try to extract key from input file.</dd> 
<dt><b>-V</b></dt> 
<dd>Extremely verbose operation</dd> 
<dt><b>-d</b></dt> 
<dd>Enable debugging.</dd> 
<dt><b>-o</b></dt> 
<dd>The output file (if left out it will be named &lt;input_file&gt;.img).</dd>
</dl> <h2>SEE ALSO</h2>
<p>vfdecrypt(1)</p> <h2>AUTHORS</h2>
<dl> 
<dt>vu1tur &lt;to@vu1tur.eu.org&gt;</dt> 
 
<dt>Jean-Pierre Demailly &lt;demailly@fourier.ujf-grenoble.fr&gt;.</dt> 

</dl>
<p>This manual page was written by Soeren Sonnenburg &lt;sonne@debian.org&gt;, for the Debian project (but may be used by others).</p>
