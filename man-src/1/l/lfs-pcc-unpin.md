---
title: "lfs-pcc-unpin(1)"
name: "lfs-pcc-unpin"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-pcc-unpin/"
description: "lfs-pcc-pin,lfs-pcc-unpin – set or clear pcc pin flag on Lustre file"
---

<p>lfs-pcc-pin,lfs-pcc-unpin – set or clear pcc pin flag on Lustre file</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code></code></td> <td><b>lfs pcc pin </b>[<b>--id</b>|<b>-i</b> <i>ID</i>] <i>FILE</i> [<i>FILE</i>...]</td> </tr>
</table><table> <tr> <td><code></code></td> <td><b>lfs pcc unpin </b>[<b>--id</b>|<b>-i</b> <i>ID</i>] <i>FILE</i> [<i>FILE</i>...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Set/Clear flag on a lustre file so that it cannot or can be removed from local cache storage by <b>lpcc_purge</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b>, <b>--id</b></dt> 
<dd>The ARCHIVE <i>ID</i> to be pinned or un-pinned. If <i>ID</i> is not specified, use the first archive attached to the mounted filesystem by default.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Set PCC pin flag on file <b>/mnt/lustre/file</b> for archive ID <b>2</b> so that once copied to local cache, it will not be removed automatically by <b>lpcc_purge</b>:</p>
<pre><b>$ lfs pcc pin -i 2 /mnt/lustre/file</b>
</pre>
<p>Clear PCC pin flag on file <b>/mnt/lustre/file</b> for archived ID <b>2</b> so that if it is in local cache storage, it can be removed automatically by <b>lpcc_purge</b>:</p>
<pre><b>$ lfs pcc unpin -i 2 /mnt/lustre/file</b>
</pre> <h2>AVAILABILITY</h2>
<p>The <b>lfs pcc pin</b> command is part of the <b>lustre</b>(7) filesystem package since release 2.17.0.</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-pcc</b>(1), <b>lfs-pcc-attach</b>(1), <b>lfs-pcc-detach</b>(1), <b>lfs-pcc-state</b>(1), <b>llapi_pcc_attach</b>(3), <b>mdt.enable_pin_gid</b>(4)</p>
