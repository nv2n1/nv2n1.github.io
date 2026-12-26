---

title: "git-verify-pack(1)"
name: "git-verify-pack"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-verify-pack/"
description: "git-verify-pack – Validate packed Git archive files"
---

<p>git-verify-pack – Validate packed Git archive files</p> <h2>SYNOPSIS</h2>
<pre><code>git verify-pack [-v | --verbose] [-s | --stat-only] [--] &lt;pack&gt;.idx...</code></pre><h2>DESCRIPTION</h2>
<p>Read each idx file for packed Git archive given on the command line, and verify the idx file and the corresponding pack file.</p> <h2>OPTIONS</h2>
<p><b>-v</b>, <b>--verbose</b></p>
<p>After verifying the pack, show the list of objects contained in the pack and a histogram of delta chain length.</p>
<p><b>-s</b>, <b>--stat-only</b></p>
<p>Do not verify the pack contents; only show the histogram of delta chain length. With <b>--verbose</b>, the list of objects is also shown.</p>
<p><b>--</b></p>
<p>Do not interpret any more arguments as options.</p> <h2>OUTPUT FORMAT</h2>
<p>When specifying the <b>-v</b> option the format used is:</p>
 <pre>object-name type size size-in-packfile offset-in-packfile</pre> <p>for objects that are not deltified in the pack, and</p>
 <pre>object-name type size size-in-packfile offset-in-packfile depth base-object-name</pre> <p>for objects that are deltified.</p> <h2>GIT</h2>
<p>Part of the <b><a href="/docs/linux/man/1-git/">git</a></b>(1) suite</p>
