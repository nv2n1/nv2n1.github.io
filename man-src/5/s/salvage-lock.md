---
title: "salvage.lock(5)"
name: "salvage-lock"
section: "5"
letter: "s"
url: "/docs/linux/man/5-salvage-lock/"
description: "salvage.lock – Prevents multiple simultaneous salvage operations on a partition"
---

<p>salvage.lock – Prevents multiple simultaneous salvage operations on a partition</p> <h2>DESCRIPTION</h2>
<p>The <i>salvage.lock</i> file guarantees that only one Salvager (<b>salvager</b> process) runs at a time on a file server machine (the single process can fork multiple subprocesses to salvage multiple partitions in parallel). As the Salvager initializes, it creates the empty (zero-length) file in the <i>/var/lib/openafs/local</i> directory and invokes the <b>flock</b> system call on it. It removes the file when it completes the salvage operation. Because the Salvager must lock the file to run, only one Salvager can run at a time.</p> <h2>SEE ALSO</h2>
<p><b>salvager</b>(8)</p> <h2>COPYRIGHT</h2>
<p>IBM Corporation 2000. &lt;http://www.ibm.com/&gt; All Rights Reserved.</p>
<p>This documentation is covered by the IBM Public License Version 1.0. It was converted from HTML to POD by software written by Chas Williams and Russ Allbery, based on work by Alf Wachsmann and Elizabeth Cassell.</p>
