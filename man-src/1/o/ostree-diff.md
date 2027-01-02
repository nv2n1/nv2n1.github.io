---
title: "ostree-diff(1)"
name: "ostree-diff"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-diff/"
description: "ostree-diff – Compare a directory against a revision"
---

<p>ostree-diff – Compare a directory against a revision</p> <h2>SYNOPSIS</h2>
<pre><code>ostree diff [OPTIONS...] {REV_OR_DIR} {REV_OR_DIR}</code></pre><h2>DESCRIPTION</h2>
<p>Compare a directory or revision against another directory or revision. If REV_OR_DIR starts with `/` or `./`, it is interpreted as a directory, otherwise a revision. Shows files and directories modified, added, and deleted. If there is a file in the second REV_OR_DIR not in the first, it will show with an &quot;A&quot; for &quot;added&quot;. If a file in the first REV_OR_DIR is not in the second, it shows &quot;D&quot; for &quot;deleted&quot;. &quot;M&quot; for &quot;modified&quot; will also show.</p> <h2>OPTIONS</h2>
<p><b>--stats</b></p>
<p>Print various statistics.</p>
<p><b>--fs-diff</b></p>
<p>Print filesystem diff.</p>
<p><b>--owner-uid</b></p>
<p>Use file ownership user id for local files.</p>
<p><b>--owner-gid</b></p>
<p>Use file ownership group id for local files.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree diff my-branch^ my-branch</b></p>
 <pre>        A   /testdirectory
        M   /helloworld.txt</pre> <p><b>$ ostree diff my-branch my-branch^</b></p>
 <pre>        D   /testdirectory
        M   /helloworld.txt</pre>
