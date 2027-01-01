---
title: "arptables-restore(8)"
name: "arptables-restore"
section: "8"
letter: "a"
url: "/docs/linux/man/8-arptables-restore/"
description: "arptables-restore – Restore ARP Tables"
---

<p>arptables-restore – Restore ARP Tables</p> <h2>SYNOPSIS</h2>
<pre><code>arptables-restore</code></pre><h2>DESCRIPTION</h2>
<p><b>arptables-restore</b> is used to restore ARP Tables from data specified on STDIN or via a file as first argument. Use I/O redirection provided by your shell to read from a file</p>
<dl> 
<dt><b>arptables-restore</b></dt> 
<dd>flushes (deletes) all previous contents of the respective ARP Table.</dd>
</dl> <h2>BUGS</h2>
<p>None known as of arptables-0.0.4 release</p> <h2>AUTHOR</h2>
<p>Jesper Dangaard Brouer &lt;brouer@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arptables-save/">arptables-save</a></b>(8), <b><a href="/docs/linux/man/8-arptables/">arptables</a></b>(8)</p>
