---
title: "jetring-apply(1)"
name: "jetring-apply"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-apply/"
description: "jetring-apply – apply a changeset to a keyring"
---

<p>jetring-apply – apply a changeset to a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-apply keyring.gpg changeset</code></pre><h2>DESCRIPTION</h2>
<p>Given an existing gpg keyring file and a changeset, applies the changeset to the file.</p>
<p>This is a low-level command that is used by a higher level command, jetring-build, to generate a keyring. It rarely needs to be called by hand.</p> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7) <b>jetring-review</b>(1) <b>jetring-build</b>(1)</p>
