---

title: "git-verify-tag(1)"
name: "git-verify-tag"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-verify-tag/"
description: "git-verify-tag – Check the GPG signature of tags"
---

<p>git-verify-tag – Check the GPG signature of tags</p> <h2>SYNOPSIS</h2>
<pre><code>git verify-tag [-v | --verbose] [--format=&lt;format&gt;] [--raw] &lt;tag&gt;...</code></pre><h2>DESCRIPTION</h2>
<p>Validates the gpg signature created by <b>git</b> <b>tag</b> in the tag objects listed on the command line.</p> <h2>OPTIONS</h2>
<p><b>--raw</b></p>
<p>Print the raw gpg status output to standard error instead of the normal human-readable output.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Print the contents of the tag object before validating it.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
