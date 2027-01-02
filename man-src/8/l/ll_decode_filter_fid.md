---
title: "ll_decode_filter_fid(8)"
name: "ll_decode_filter_fid"
section: "8"
letter: "l"
url: "/docs/linux/man/8-ll_decode_filter_fid/"
description: "ll_decode_filter_fid – display Lustre Object ID and MDT parent FID"
---

<p>ll_decode_filter_fid – display Lustre Object ID and MDT parent FID</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>ll_decode_filter_fid</code></td> <td><i>object_file</i> [<i>object_file ...</i>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><b>ll_decode_filter_fid</b> decodes and prints the Lustre OST object ID and MDT FID and stripe index for the specified OST object(s), which is stored in the &quot;trusted.fid&quot; attribute on each OST object. This is accessible to <b>ll_decode_filter_fid</b> when the OST filesystem is mounted locally as type ldiskfs for maintenance.</p>
<p>The &quot;trusted.fid&quot; extended attribute is stored on each OST object when it is first modified (data written or attributes set) and is not accessed or modified by Lustre after that time.</p>
<p>The OST object ID (objid) is useful in case of OST directory corruption, though normally the</p> <h2>EXAMPLES</h2>
<pre><b>root@oss1# cd /mnt/ost/lost+found</b>
<b>root@oss1# ll_decode_filter_fid #12345[4,5,8]</b>
#123454: objid=690670 seq=0 parent=[0x751c5:0xfce6e605:0x0]
#123455: objid=614725 seq=0 parent=[0x18d11:0xebba84eb:0x1]
#123458: objid=533088 seq=0 parent=[0x21417:0x19734d61:0x0]
</pre>
<p>This shows that the 3 files in lost+found have decimal object IDs 690670, 614725, and 533088, respectively. The object sequence number (formerly object group) is 0 for all current OST objects.</p>
<p>The MDT parent inode FIDs are hexadecimal numbers of the form sequence:oid:idx. Since the sequence number is below 0x100000000 in all these cases, the FIDs are in the IGIF (legacy Inode and Generation In FID) namespace and are mapped directly to the MDT inode = seq and generation = oid values, so the MDT inodes are 0x751c5, 0x18d11, and 0x21417 respectively. For objects with MDT parent sequence numbers above 0x200000000, this indicates that the FID needs to be mapped via the MDT Object Index (OI) file on the MDT to determine the internal inode number.</p>
<p>The idx field shows the stripe number of this OST object in the Lustre RAID-0 striped file.</p> <h2>AVAILABILITY</h2>
<p><b>ll_decode_filter_fid</b> is part of the <b>lustre</b>(7) filesystem package since release 2.0.0</p> <h2>SEE ALSO</h2>
<p><b>lustre</b>(7)</p>
