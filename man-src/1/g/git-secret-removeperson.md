---
title: "git-secret-removeperson(1)"
name: "git-secret-removeperson"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-removeperson/"
description: "git-secret-removeperson – removes user´s public key from repo keyring."
---

<p><b>git-secret-removeperson</b> - removes user´s public key from repo keyring.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret removeperson &lt;emails&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-removeperson</b> - removes public keys for passed email addresses from repo´s <b>git-secret</b> keyring.</p>
<p>This command is used to begin the process of disallowing a user from encrypting and decrypting secrets with <b>git-secret</b>.</p>
<p>If you remove a user´s access with <b>git-secret-removeperson</b>, and then run <b>git-secret-reveal</b> and <b>git-secret-hide -r</b>, that user will no longer be able user to decrypt the hidden files.</p> <h2>OPTIONS</h2>
<pre>-h  - shows this help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-removeperson</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-tell(1) <i>https://git-secret.io/git-secret-tell</i>, git-secret-remove(1) <i>https://git-secret.io/git-secret-remove</i>, git-secret-clean(1) <i>https://git-secret.io/git-secret-clean</i></p>
