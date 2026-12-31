---

title: "gidd_alloc(1)"
name: "gidd_alloc"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gidd_alloc/"
description: "gidd_alloc – HTCondor Manual"
---

<p>gidd_alloc – HTCondor Manual</p>
<p>find a GID within the specified range which is not used by any process</p>
 <h2>SYNOPSIS</h2>
<pre><code>gidd_alloc min-gid max-gid</code></pre><h2>DESCRIPTION</h2>
<p>This program will scan the alive PIDs, looking for which GID is unused in the supplied, inclusive range specified by the required arguments <i>min-gid</i> and <i>max-gid</i>. Upon finding one, it will add the GID to its own supplementary group list, and then scan the PIDs again expecting to find only itself using the GID. If no collision has occurred, the program exits, otherwise it retries.</p> <h2>GENERAL REMARKS</h2>
<p>This is a program only available for the Linux ports of HTCondor.</p> <h2>EXIT STATUS</h2>
<p><i>gidd_alloc</i> will exit with a status value of 0 (zero) upon success, and it will exit with the value 1 (one) upon failure.</p> <h2>Author</h2>
<p>HTCondor Team</p> <h2>Copyright</h2>
<p>1990-2026, Center for High Throughput Computing, Computer Sciences Department, University of Wisconsin-Madison, Madison, WI, US. Licensed under the Apache License, Version 2.0.</p>
