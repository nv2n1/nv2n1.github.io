---
title: "dump.exfat(8)"
name: "dump-exfat"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dump-exfat/"
description: "dump.exfat – Show on-disk information of exfat filesystem"
---

<p>dump.exfat – Show on-disk information of exfat filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>dump.exfat [ -d file-path ] [ -s dir-path ] [ -r ] device
dump.exfat -V</code></pre><h2>DESCRIPTION</h2>
<p><b>dump.exfat</b> Print on-disk information from given device that formatted by exFAT filesystem.</p>
<p>Note: For printing information of directory entries, the absence of &quot;double-link&quot; does not indicate the cluster is not doubly allocated if the scan is not started from the root directory with the recursive option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits.</dd> 
<dt><b>-d</b>, <b>--dentry-set=<i>path</i></b></dt> 
<dd>Print information of directory entries from a given path that exits in the given device.</dd> 
<dt><b>-s</b>, <b>--scan-dir=<i>dir-path</i></b></dt> 
<dd>Scan and print information of directory entries from a given path that exits in the given device.</dd> 
<dt><b>-r</b>, <b>--recursive</b></dt> 
<dd>Scan and print information of directory entries from a given path recursively that exits in the given device. Only works with -s option.</dd> 
<dt><b>-c</b>, <b>--cluster-chain</b></dt> 
<dd>Print the cluster chain while printing the directory entry information. Only works with -d/-s option.</dd>
</dl>
