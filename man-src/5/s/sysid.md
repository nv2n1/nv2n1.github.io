---
title: "sysid(5)"
name: "sysid"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sysid/"
description: "sysid – Lists file server machine interface addresses registered in VLDB"
---

<p>sysid – Lists file server machine interface addresses registered in VLDB</p> <h2>DESCRIPTION</h2>
<p>The <i>sysid</i> file records the network interface addresses that the File Server (<b>fileserver</b> process) registers in the Volume Location Database (VLDB) for the local file server machine.</p>
<p>Each time the File Server restarts, it builds a list of interfaces on the local machine by reading the <i>/var/lib/openafs/local/NetInfo</i> file, if it exists. If the file does not exist, the File Server uses the list of network interfaces configured with the operating system. It then removes from the list any addresses that appear in the <i>/var/lib/openafs/local/NetRestrict</i> file, if it exists. The File Server records the resulting list in the binary-format <i>sysid</i> file and registers the interfaces in the VLDB.</p>
<p>When the Cache Manager requests volume location information, the Volume Location (VL) Server provides all of the interfaces registered for each server machine that houses the volume. This enables the Cache Manager to make use of multiple addresses when accessing AFS data stored on a multihomed file server machine.</p> <h2>CAUTIONS</h2>
<p>The <i>sysid</i> file is unique to each file server machine, and must not be copied from one machine to another. If it is a common practice in the cell to copy the contents of the <i>/var/lib/openafs/local</i> directory from an existing file server machine to a newly installed one, be sure to remove the <i>sysid</i> file from the new machine before starting the &quot;fs&quot; trio of processes, which includes the <b>fileserver</b> process.</p>
<p>A maximum of 15 file server interface addresses can be registered in the VLDB.</p> <h2>SEE ALSO</h2>
<p><b>NetInfo</b>(5), <b>NetRestrict</b>(5), <b>vldb.DB0</b>(5), <b>fileserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
