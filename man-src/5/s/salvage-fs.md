---
title: "SALVAGE.fs(5)"
name: "salvage-fs"
section: "5"
letter: "s"
url: "/docs/linux/man/5-salvage-fs/"
description: "SALVAGE.fs – Triggers salvaging of AFS server partitions"
---

<p>SALVAGE.fs – Triggers salvaging of AFS server partitions</p> <h2>DESCRIPTION</h2>
<p>The <i>SALVAGE.fs</i> file, if present in a file server machine's <i>/var/lib/openafs/local</i> directory, indicates to the Basic OverSeer (BOS) Server (<b>bosserver</b> process) that it must invoke the Salvager (<b>salvager</b> process) during recovery from a failure of the File Server (<b>fileserver</b> process).</p>
<p>The BOS Server creates the zero-length file each time it starts or restarts the &quot;fs&quot; process. When the File Server exits normally (for example, in response to the <b>bos shutdown</b> or <b>bos stop</b> command), the BOS Server removes the file. However, if the File Server exits unexpectedly, the file remains in the <i>/var/lib/openafs/local</i> directory as a signal that the BOS Server must invoke the Salvager process to repair any file system inconsistencies possibly introduced during the failure, before restarting the File Server and Volume Server processes.</p>
<p>Do not create or remove this file. To invoke the Salvager process directly, use the <b>bos salvage</b> command or log onto the file server machine as the local superuser &quot;root&quot; and issue the <b>salvager</b> command.</p> <h2>SEE ALSO</h2>
<p><b>bos_salvage</b>(8), <b>bosserver</b>(8), <b>fileserver</b>(8), <b>salvager</b>(8), <b>volserver</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
