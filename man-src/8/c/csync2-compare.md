---
title: "csync2-compare(8)"
name: "csync2-compare"
section: "8"
letter: "c"
url: "/docs/linux/man/8-csync2-compare/"
description: "csync2-compare – simulate a directory sync between two hosts"
---

<p>csync2-compare – simulate a directory sync between two hosts</p> <h2>SYNOPSIS</h2>
<pre><code>csync2-compare [-v] host1 host2 basedir</code></pre><h2>DESCRIPTION</h2>
<p><b>csync2-compare</b> compares the synchronization for the directory basedir in one direction (host1 -&gt; host2) with the synchronization in the other direction (host2 -&gt; host1). Only files that differ between the hosts are reported.</p>
<p>This command uses ssh for starting csync2 on hosts and works best when public key authentication is in place.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v</b></dt> 
<dd>Produce a more verbose output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>csync2</b>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Valentin Vidic &lt;Valentin.Vidic@CARNet.hr&gt; for the Debian project (but may be used by others).</p>
