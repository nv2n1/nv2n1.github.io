---
title: "submittodebian(1)"
name: "submittodebian"
section: "1"
letter: "s"
url: "/docs/linux/man/1-submittodebian/"
description: "submittodebian – submit changes in Debian source tree to Debian"
---

<p>submittodebian – submit changes in Debian source tree to Debian</p> <h2>SYNOPSIS</h2>
<pre><code>submittodebian</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>submittodebian</b> command.</p>
<p><b>submittodebian</b> was created to help bridge a gap between Debian and Ubuntu, namely by making it trivially easy to submit your changes to a Debian package to the Debian bug tracking system.</p>
<p>It expects to find the .dsc and diff.gz of the current version (which you likely just created) and the previous one in the parent directory. By examining debian/changelog it will extract the information it needs to:</p>
<p>1. Extract the debdiff containing your changes.</p>
<p>2. Open the debdiff in your $EDITOR so that you can remove any Ubuntu specific changes.</p>
<p>3. Extract your changelog entry so that you can create a bug report from it.</p>
<p>4. Start reportbug with the debdiff attached and with the text of the changelog entry.</p> <h2>SEE ALSO</h2>
<p><b>reportbug</b>(1).</p> <h2>AUTHOR</h2>
<p>submittodebian and this man page were written by Soren Hansen &lt;soren@ubuntu.com&gt;.</p>
<p>Both are released under the GNU General Public License, version 2 or later.</p>
