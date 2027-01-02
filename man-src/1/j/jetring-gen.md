---
title: "jetring-gen(1)"
name: "jetring-gen"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-gen/"
description: "jetring-gen – generates changesets for changes between two keyrings"
---

<p>jetring-gen – generates changesets for changes between two keyrings</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-gen oldring.gpg newring.gpg [comment]</code></pre><h2>DESCRIPTION</h2>
<p>If you have two keyrings, one being an old version of the other, this command can generate a sequence of changesets that, when applied to the old keyring with jetring-apply, should generate the new keyring.</p>
<p>The optional comment parameter is a comment to put in each changeset.</p>
<p>The names of the generated changesets will be output to stdout.</p> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7) <b>jetring-apply</b>(1)</p>
