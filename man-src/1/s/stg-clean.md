---

title: "stg-clean(1)"
name: "stg-clean"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-clean/"
description: "stg-clean – Delete empty patches from the series"
---

<p>stg-clean – Delete empty patches from the series</p> <h2>SYNOPSIS</h2>
<pre><code>stg clean [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Delete the empty patches from the entire series by default, or only empty patches from the applied or unapplied patches. A patch is considered empty if its tree is the same as its parent.</p> <h2>OPTIONS</h2>
<p>-A, --applied</p>
<p>Delete empty applied patches</p>
<p>-U, --unapplied</p>
<p>Delete empty unapplied patches</p> <h2>STGIT</h2>
<p>Part of the StGit suite - see <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1)</p>
