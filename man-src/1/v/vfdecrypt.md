---
title: "vfdecrypt(1)"
name: "vfdecrypt"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vfdecrypt/"
description: "vfdecrypt – decrypt encrypted filevault disk images"
---

<p>vfdecrypt – decrypt encrypted filevault disk images</p> <h2>SYNOPSIS</h2>
<pre><code>vfdecrypt -i in-file -p password -o out-file</code></pre><h2>DESCRIPTION</h2>
<p>vile fault decrypts encrypted Mac OS X disk image files. It supports both version 1 and 2 of the non-documented proprietary format.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b></dt> 
<dd>Path to the input file. Usually an encrypted disk image. It's also kosher to redirect from STDIN.</dd> 
<dt><b>-e</b></dt> 
<dd>Try to extract key from input file.</dd> 
<dt><b>-k</b></dt> 
<dd>The alphanumeric key you wish to use to decrypt the disk file.</dd> 
<dt><b>-p</b></dt> 
<dd>The password you wish to use to decrypt the disk file.</dd> 
<dt><b>-o</b></dt> 
<dd>The output file. It's also kosher to redirect to STDOUT.</dd>
</dl> <h2>SEE ALSO</h2>
<p>vfcrack(1)</p> <h2>BUGS</h2>
<p>Feel free to report them or to submit patches.</p> <h2>AUTHORS</h2>
<p>Ralf-Philipp Weinmann &lt;ralf@coderpunks.org&gt;</p>
<dl> 
<dt>David Hulton &lt;dhulton@openciphers.org&gt;</dt> 
 
<dt>Jacob Appelbaum &lt;jacob@appelbaum.net&gt;</dt> 

</dl>
