---
title: "FORCESALVAGE(5)"
name: "forcesalvage"
section: "5"
letter: "f"
url: "/docs/linux/man/5-forcesalvage/"
description: "FORCESALVAGE – Forces salvage of entire partition"
---

<p>FORCESALVAGE – Forces salvage of entire partition</p> <h2>DESCRIPTION</h2>
<p>The <i>FORCESALVAGE</i> file, if present on an AFS server partition (that is, in a <i>/vicep</i> directory), signals that the Salvager must salvage the entire partition. The AFS-modified version of the <b>fsck</b> program creates the empty (zero-length) file when it discovers corruption on the partition. The Salvager removes the file when it completes the salvage operation.</p>
<p>When the File Server detects the presence of the file on a partition on which it is attaching volumes, it stops, detaches any volumes that are already attached, and exits after recording a message in the <i>/var/log/openafs/FileLog</i> file. The Bos Server then invokes the Salvager to salvage the partition.</p> <h2>SEE ALSO</h2>
<p><b>FileLog</b>(5), <b>bosserver</b>(8), <b>fileserver</b>(8), <b>salvager</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
