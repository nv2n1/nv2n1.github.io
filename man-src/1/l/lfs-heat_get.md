---
title: "lfs-heat_get(1)"
name: "lfs-heat_get"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-heat_get/"
description: "lfs-heat_get, lfs-heat_set – commands used to interact with file heat features"
---

<p>lfs-heat_get, lfs-heat_set – commands used to interact with file heat features</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs heat_get</code></td> <td><i>FILE</i>...</td> </tr>
</table><table> <tr> <td><code>lfs heat_set</code></td> <td>[<b>--help</b>|<b>-h</b>] [<b>--clear</b>|<b>-c</b>] [<b>--on</b>|<b>-O</b>] [<b>--off</b>|<b>-o</b>] <i>FILE</i>...</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>These are a set of lfs commands used to interact with Lustre file heat feature. Currently file heat is only stored in memory with file inode, it might be reset to be zero at any time with the release of the inode due to memory reclaim. <b>lfs heat_get</b> gets the file heat on the file list. <b>lfs heat_set</b> sets the provided file with heat flags on the file list.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b>, <b>--clear</b></dt> 
<dd>Clear file heat on given files.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Print usage message.</dd> 
<dt><b>-o</b>, <b>--off</b></dt> 
<dd>Turn off file heat on given files.</dd> 
<dt><b>-O</b>, <b>--on</b></dt> 
<dd>Turn on file heat on given files.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Turn on file heat support for the Lustre filesystem:</p> <pre><b># lctl set_param llite.$FSNAME*.file_heat=1</b>
</pre> <p>Turn off file heat support for the Lustre filesystem:</p> <pre><b># lctl set_param llite.$FSNAME*.file_heat=0</b>
</pre> <p>Display current file heat for foo:</p> <pre><b># lfs heat_get /mnt/lustre/foo</b>
flags: 0
readsample: 0
writesample: 16
readbyte: 0
writebyte: 16777216
</pre> <p>Clear the file heat for foo:</p> <pre><b># lfs heat_set -c /mnt/lustre/foo</b>
</pre> <p>Turn off file heat for foo:</p> <pre><b># lfs heat_set -o /mnt/lustre/foo</b>
</pre> <p>Turn on file heat for foo:</p> <pre><b># lfs heat_set -O /mnt/lustre/foo</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs heat_get</b> and <b>lfs heat_set</b> commands are part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lustre</b>(7)</p>
