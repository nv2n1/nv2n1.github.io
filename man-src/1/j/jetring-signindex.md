---
title: "jetring-signindex(1)"
name: "jetring-signindex"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-signindex/"
description: "jetring-signindex – gpg sign an index file"
---

<p>jetring-signindex – gpg sign an index file</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-signindex dir</code></pre><h2>DESCRIPTION</h2>
<p>This command uses gpg to sign the dir/index file.</p>
<p>This is a low-level command, that is run by higher-level commands in jetring. Any jetring command that modifies a jetring directory and needs to add a changeset to its index file, will run jetring-signindex at the end, if the index file was previously signed, or if JETRING_SIGN is set.</p>
<p>So normally, you don't need to call this command by hand, though it can be useful when first creating a changeset directory, to force the index file to get signed.</p> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7)</p>
