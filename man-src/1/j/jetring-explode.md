---
title: "jetring-explode(1)"
name: "jetring-explode"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-explode/"
description: "jetring-explode – import a keyring into a list of changesets"
---

<p>jetring-explode – import a keyring into a list of changesets</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-explode keyring.gpg dir</code></pre><h2>DESCRIPTION</h2>
<p>Takes an existing keyring and explodes it to a collection of changesets in the specified jetring directory, and adds them to the dir/index file. Only intended to be used when importing existing keyrings into jetring.</p> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7) <b>jetring-gen</b>(1)</p>
