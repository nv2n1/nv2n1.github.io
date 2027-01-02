---
title: "jetring-review(1)"
name: "jetring-review"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-review/"
description: "jetring-review – review a changeset to a keyring"
---

<p>jetring-review – review a changeset to a keyring</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-review [-d] keyring.gpg changeset</code></pre><h2>DESCRIPTION</h2>
<p>Given an existing gpg keyring file and a changeset, shows what gpg would do if it applied the changeset to the keyring. The keyring is not modified.</p>
<p>Syntax is the same as jetring-apply, and except for not modifying the keyring, it behaves the same.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Also run jetring-diff to show a diff of the changes the changeset would make the the keyring.</dd>
</dl> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7) <b>jetring-review</b>(1) <b>jetring-apply</b>(1) <b>jetring-diff</b>(1)</p>
