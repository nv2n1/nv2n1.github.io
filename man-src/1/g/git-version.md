---

title: "git-version(1)"
name: "git-version"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-version/"
description: "git-version – Display version information about Git"
---

<p>git-version – Display version information about Git</p> <h2>SYNOPSIS</h2>
<pre><code>git version [--build-options]</code></pre><h2>DESCRIPTION</h2>
<p>With no options given, the version of <i>git</i> is printed on the standard output.</p>
<p>Note that <b>git</b> <b>--version</b> is identical to <b>git</b> <b>version</b> because the former is internally converted into the latter.</p> <h2>OPTIONS</h2>
<p>--build-options</p>
<p>Include additional information about how git was built for diagnostic purposes.</p><p>The libraries used to implement the SHA-1 and SHA-256 algorithms are displayed in the form <b>SHA-1:</b> <i>&lt;option&gt;</i> and <b>SHA-256:</b> <i>&lt;option&gt;</i>. Note that the SHA-1 options <b>SHA1_APPLE</b>, <b>SHA1_OPENSSL</b>, and <b>SHA1_BLK</b> do not use a collision detection algorithm and thus may be vulnerable to known SHA-1 collision attacks. When a faster SHA-1 implementation without collision detection is used for only non-cryptographic purposes, the algorithm is displayed in the form <b>non-collision-detecting-SHA-1:</b> <i>&lt;option&gt;</i>.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
