---
title: "afs_volume_header(5)"
name: "afs_volume_header"
section: "5"
letter: "a"
url: "/docs/linux/man/5-afs_volume_header/"
description: "afs_volume_header – Represents an AFS volume"
---

<p>afs_volume_header – Represents an AFS volume</p> <h2>DESCRIPTION</h2>
<p>The <i>Vvol_ID.vol</i> file is the header file for the AFS volume with volume ID <i>vol_ID</i>. There is one such file for each volume stored on an AFS server (<i>/vicep</i>) partition. The header file stores information that includes the volume's name, ID number, type (read/write, read-only, or backup), size and status (online, offline, or busy). To display information from the header file, use the <b>vos listvol</b> or <b>vos examine</b> command.</p>
<p>The header file points to, but does not contain, the actual data in the volume. It is not possible to access the AFS data except by mounting the volume in the AFS filespace and reading its contents through the Cache Manager.</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
