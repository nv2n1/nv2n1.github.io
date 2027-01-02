---
title: "zziplib-bin(1)"
name: "zziplib-bin"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zziplib-bin/"
description: "zzcat, zzdir, zzxorcat, zzxordir zzxorcopy – small tools using zziplib"
---

<p>zzcat, zzdir, zzxorcat, zzxordir zzxorcopy – small tools using zziplib</p> <h2>SYNOPSIS</h2>
<pre><code>zzcat FILE [...] zzdir DIR [...] zzxorcat [-HEX] FILE [...] zzxordir [-HEX] DIR [...] zzxorcopy [-HEX] FILE OUTFILE</code></pre><h2>DESCRIPTION</h2>
<p><i>zzcat</i> prints the given files to stdout, so you may want to redirect the output. The FILE can be a normal file or an inflated part of a zip archive (see OPTIONS).</p>
<p><i>zzdir</i> prints the content table to stdout of the given DIR or zipfile.</p>
<p><i>zzxorcat</i> prints the given files to stdout, so you may want to redirect the output. The FILE is an inflated part of a zip archive obfusctated with a xor value optionally given by the HEX option.</p>
<p><i>zzxordir</i> prints the content table to stdout of the given DIR or zipfile. The DIR can br an inflated part of a zip archive obfusctated with a xor value optionally given by the HEX option.</p>
<p><i>zzxorcopy</i> copies data from FILE to OUTFILE adding simple obfuscation by xor-ing each byte with the HEX value given. Remember that copying data twice with the same xor-value will result in the original file data.</p> <h2>OPTIONS</h2>
<p><i>zziplib-bin</i> tools accept the following options:</p>
<dl> 
<dt><b>FILE</b></dt> 
<dd>Input filename for reading or part (if supported by tool). Part is written as zipname/filename, e.g.: for accessing README inside of data.zip you'll specify data/README.</dd> 
<dt><b>DIR</b></dt> 
<dd>Disk directory, zipfile or inflated part of a zipfile.</dd> 
<dt><b>-HEX</b></dt> 
<dd>Hex number for xor-ing the zipfile contents. If not supplied all tools that use it take 0x55 as default value for xor-ing. <b>OUTFILE</b> Output file name for zzxorcopy.</dd>
</dl> <h2>AUTHORS</h2>
<p><b>zziplib</b> was written by Guido Draheim &lt;guidod@gmx.de&gt;.</p>
<p>This manual page was written by Ricardo Mones &lt;mones@aic.uniovi.es&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
