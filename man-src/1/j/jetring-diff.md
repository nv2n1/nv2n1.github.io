---
title: "jetring-diff(1)"
name: "jetring-diff"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jetring-diff/"
description: "jetring-diff – shows the differences between two keyrings"
---

<p>jetring-diff – shows the differences between two keyrings</p> <h2>SYNOPSIS</h2>
<pre><code>jetring-diff keyring1.gpg keyring2.gpg</code></pre><h2>DESCRIPTION</h2>
<p>Given two gpg keyrings, it displays a diff of the changes between the two keyrings. The diff is designed to be sure to show a change whenever anything changes between the two keyrings, with human readability as a secondary criteria. (It is based on gpg --with-colons output.)</p>
<p>This is a low-level command, that is run by higher-level commands like jetring-review.</p> <h2>AUTHOR</h2>
<p>Joey Hess, &lt;joey@kitenet.net&gt;.</p> <h2>SEE ALSO</h2>
<p><b>jetring</b>(7) <b>jetring-review</b>(7)</p>
