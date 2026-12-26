---
title: "photorec(8)"
name: "photorec"
section: "8"
letter: "p"
url: "/docs/linux/man/8-photorec/"
description: "photorec – Recover lost files from harddisk, digital camera and cdrom"
---

<p>photorec – Recover lost files from harddisk, digital camera and cdrom</p> <h2>SYNOPSIS</h2>
<p>photorec [/log] [/debug] [/d recup_dir] [device|image.dd|image.e01]</p><p>photorec /version</p><h2>DESCRIPTION</h2><p> <b>PhotoRec</b> is file data recovery software designed to recover lost files including video, documents and archives from Hard Disks and CDRom and lost pictures (Photo Recovery) from digital camera memory. PhotoRec ignores the filesystem and goes after the underlying data, so it'll work even if your media's filesystem is severely damaged or formatted. PhotoRec is safe to use, it will never attempt to write to the drive or memory support you are about to recover lost data from. <br/> For more information on how to use, please visit the wiki pages on www.cgsecurity.org</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>/log</b></dt> 
<dd>create a photorec.log file</dd> 
<dt><b>/debug</b></dt> 
<dd>add debug information</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-testdisk/">testdisk</a></b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8).</p> <h2>AUTHOR</h2>
<p>PhotoRec 7.2, Data Recovery Utility, February 2024 <br/> Christophe GRENIER &lt;grenier@cgsecurity.org&gt; <br/> https://www.cgsecurity.org</p>
