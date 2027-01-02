---
title: "git-secret-remove(1)"
name: "git-secret-remove"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-secret-remove/"
description: "git-secret-remove – removes files from index."
---

<p><b>git-secret-remove</b> - removes files from index.</p> <h2>SYNOPSIS</h2>
<pre><code>git secret remove [-c] &lt;pathspec&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>git-secret-remove</b> - stops files from being tracked by <b>git-secret</b>.</p>
<p>This deletes filenames from <b>.gitsecret/paths/mapping.cfg</b>, which stops these files from being tracked by <b>git-secret</b>, and from being encrypted to, or decrypted from, <b>.secret</b> encrypted versions.</p>
<p>There´s also a -c option to delete existing encrypted versions of the files provided.</p>
<p>Note unlike <b>add</b>, which automatically add pathnames to <b>.gitignore</b>, <b>remove</b> does not delete pathnames from <b>.gitignore</b>.</p>
<p>(See git-secret(7) <i>https://git-secret.io/git-secret</i> for information about renaming the .gitsecret folder using the <b>SECRETS_DIR</b> environment variable.</p> <h2>OPTIONS</h2>
<pre>-c  - deletes existing real encrypted files.
-h  - shows help.</pre> <h2>MANUAL</h2>
<p>Run <b>man git-secret-remove</b> to see this document.</p> <h2>SEE ALSO</h2>
<p>git-secret-add(1) <i>https://git-secret.io/git-secret-add</i>, git-secret-clean(1) <i>https://git-secret.io/git-secret-clean</i>, git-secret-removeperson(1) <i>https://git-secret.io/git-secret-removeperson</i></p>
