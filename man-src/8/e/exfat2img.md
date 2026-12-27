---
title: "exfat2img(8)"
name: "exfat2img"
section: "8"
letter: "e"
url: "/docs/linux/man/8-exfat2img/"
description: "exfat2img – dump metadata of an exFAT filesystem"
---

<p>exfat2img – dump metadata of an exFAT filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>exfat2img [ -o path] [ -V ] device
exfat2img -V</code></pre><h2>DESCRIPTION</h2>
<p><b>exfat2img</b> dump metadata of exFAT filesystems for debugging. <b>exfat2img</b> dump boot sector, File Allcation Table, Bitmap and all metadata which can reach from root directory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o --output</b></dt> 
<dd>Specify output result file. If filesystem to which output file is written does not support sparse file, you should use '-' in place of <i>path</i>. Because a dump image generated from stdout has a special format, when restoring a partition from it, exfat2img should be used. See Examples.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>Dump metadata into a sparse file.</p>
<pre>$<b> exfat2img -o sda1.dump /dev/sda1</b>
Dump metadata into standard out and restore a partition
$<b> exfat2img -o - /dev/sda1 | bzip2 &gt; sda1.dump.bz2</b>
$<b> bzip2 -dc sda1.dump.bz2 | exfat2img -o /dev/sdb1 -</b></pre>
