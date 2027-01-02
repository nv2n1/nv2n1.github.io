---
title: "grep-merges(1)"
name: "grep-merges"
section: "1"
letter: "g"
url: "/docs/linux/man/1-grep-merges/"
description: "grep-merges – search for outstanding merges from Debian"
---

<p>grep-merges – search for outstanding merges from Debian</p> <h2>SYNOPSIS</h2>
<pre><code>grep-merges [string]</code></pre><h2>DESCRIPTION</h2>
<p><b>grep-merges</b> searches merges.ubuntu.com for pending merges from Debian. If a <i>string</i> is given, it will list all merges whose source package name, last changelog author, or last uploader contain that string. Otherwise, it will list all merges.</p> <h2>EXAMPLES</h2>
<pre>$ grep-merges cjwatson
tzsetup Colin Watson &lt;cjwatson@ubuntu.com&gt;
console-setup   Colin Watson &lt;cjwatson@ubuntu.com&gt;</pre> <h2>AUTHOR</h2>
<p><b>grep-merges</b> and this manual page were written by Colin Watson &lt;cjwatson@ubuntu.com&gt;.</p>
<p>Both are released under the terms of the GNU General Public License, version 3 or (at your option) any later version.</p>
