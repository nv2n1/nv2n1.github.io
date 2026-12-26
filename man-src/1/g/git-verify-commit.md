---

title: "git-verify-commit(1)"
name: "git-verify-commit"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-verify-commit/"
description: "git-verify-commit – Check the GPG signature of commits"
---

<p>git-verify-commit – Check the GPG signature of commits</p> <h2>SYNOPSIS</h2>
<pre><code>git verify-commit [-v | --verbose] [--raw] &lt;commit&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Validates the GPG signature created by <b>git</b> <b>commit</b> <b>-S</b> on the commit objects given on the command line.</p> <h2>OPTIONS</h2>
<p><b>--raw</b></p>
<p>Print the raw gpg status output to standard error instead of the normal human-readable output.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print the contents of the commit object before validating it.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
