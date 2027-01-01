---
title: "lfs-pcc-detach(1)"
name: "lfs-pcc-detach"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lfs-pcc-detach/"
description: "lfs-pcc-detach, lfs-pcc-detach_fid – Detach given files from PCC"
---

<p>lfs-pcc-detach, lfs-pcc-detach_fid – Detach given files from PCC</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>lfs pcc detach</code></td> <td>[<b>--keep</b>|<b>-k</b>] <i>FILE</i> [...]</td> </tr>
</table><table> <tr> <td><code>lfs pcc detach_fid</code></td> <td>[<b>--keep</b>|<b>-k</b>] {<b>--mnt</b>|<b>-m</b> <i>MNTPATH</i>} <i>FID</i> [...]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Detach specified <i>FILE</i> or <i>FID</i> from the persistent client cache.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-k</b>, <b>--keep</b></dt> 
<dd>By default, the detach command will detach <i>FILE</i> from PCC permanently and remove the PCC copy after detach. This option will only detach the file in memory, but keep the PCC copy in cache. It allows the detached file to be attached automatically at next open if the cached copy of the file is still valid.</dd> 
<dt><b>-m</b>, <b>--mnt</b></dt> 
<dd>Specify the Lustre client mountpoint for the file <i>FID</i> to be detached.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Detach the file permanently from PCC. The cached file on PCC will be removed after detach. IO to the file will come to Lustre OSTs after this command:</p> <pre><b>$ lfs pcc detach /mnt/lustre/test</b></pre> 
<p>Detach the file referenced by FID &quot;0x200005348:0x101:0x0&quot; from PCC permanently, and the cached file on PCC will be removed after detach:</p> <pre><b>$ lfs pcc detach_fid -m /mnt/lustre 0x200005348:0x101:0x0</b></pre> 
<p>Detach the file &quot;/mnt/lustre/test&quot; from PCC. The client will try to attach this file again at the next open if the cached copy is still valid:</p> <pre><b>$ lfs pcc detach -k /mnt/lustre/test</b></pre> 
<p>Detach the file referenced by FID &quot;0x200000401:0x1:0x0&quot; from PCC. The client will try to attach this file again at the next open if the cached copy is still valid:</p> <pre><b>$ lfs pcc detach_fid -k -m /mnt/lustre 0x200000401:0x1:0x0</b></pre>  <h2>AVAILABILITY</h2>
<p><b>lfs pcc detach</b> is part of the <b>lustre</b>(7) filesystem package since release 2.13.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lfs-pcc</b>(1), <b>lfs-pcc-attach</b>(1), <b>lfs-pcc-pin</b>(1), <b>llapi_pcc_detach</b>(3), <b>lctl-pcc</b>(8)</p>
