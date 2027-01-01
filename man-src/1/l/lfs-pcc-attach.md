---
title: "lfs-pcc-attach(1)"
name: "lfs-pcc-attach"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-pcc-attach/"
description: "lfs-pcc-attach – attach file to local cache filesystem"
---

<p>lfs-pcc-attach – attach file to local cache filesystem</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs pcc attach</code></td> <td>[<b>-rw</b>] [<b>--id</b>|<b>-i</b> <i>ID</i>] <i>FILE</i> [...]</td> </tr>
</table><table> <tr> <td><code>lfs pcc attach_fid</code></td> <td>[<b>-rw</b>] [<b>--id</b>|<b>-i</b> <i>ID</i>] {<b>--mnt</b>|<b>-m</b> <i>MNTPATH</i>} <i>FID</i> [...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Attach and copy the specified files into the persistent client cache. Use <b>lfs pcc detach</b> to remove the cached files from PCC either manually, or through automatic mechanisms for the purpose of the cache space management.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--id</b></dt> 
<dd>The ARCHIVE <i>ID</i> to choose which backend for the cached <i>FILE</i>. If <i>ID</i> is not specified, use the first archive attached to the mounted filesystem by default.</dd> 
<dt><b>-m</b>, <b>--mnt</b></dt> 
<dd>Specify the Lustre client mountpoint for the file <i>FID</i> to be attached.</dd> 
<dt><b>-r</b>, <b>--readonly</b></dt> 
<dd>Attach the file in read-only mode. This is the default.</dd> 
<dt><b>-w</b>, <b>--write</b></dt> 
<dd>Attach the file in read-write mode.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Attach an existing file into PCC with archive ID 1 and copy data from Lustre to cache device. Reads from the Lustre file will direct to the PCC-RO copy:</p> <pre><b>$ lfs pcc attach -i 1 /mnt/lustre/file</b></pre> 
<p>Read-only attach file referenced by FID &quot;0x200000401:0x1:0x0&quot; in filesystem <b>/mnt/lustre</b> using the first/only cache ID for that mountpoint:</p> <pre><b>$ lfs pcc attach_fid -r -m /mnt/lustre 0x200000401:0x1:0x0</b></pre>  <h2>AVAILABILITY</h2>
<p>The <b>lfs pcc attach</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.13.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-pcc</b>(1), <b>lfs-pcc-detach</b>(1), <b>lfs-pcc-pin</b>(1), <b>lfs-pcc-state</b>(1), <b>llapi_pcc_attach</b>(3), <b>llite.pcc_attach_thread_max</b>(4), <b>lctl-pcc</b>(8)</p>
