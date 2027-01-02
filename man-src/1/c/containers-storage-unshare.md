---
title: "containers-storage-unshare(1)"
name: "containers-storage-unshare"
section: "1"
letter: "c"
url: "/docs/linux/man/1-containers-storage-unshare/"
description: "containers-storage-unshare – Run a command in a user namespace"
---

<p>containers-storage-unshare – Run a command in a user namespace</p>
 <h2>SYNOPSIS</h2>
<pre><code>containers-storage unshare [command [...]]</code></pre><h2>DESCRIPTION</h2>
<p>Sets up a user namespace using mappings configured for the current user and runs either a specified command or the current user's shell.</p>
 <h2>EXAMPLE</h2>
<pre>containers-storage unshare id
</pre>
 <h2>SEE ALSO</h2>
<p>containers-storage-status(1)</p>
