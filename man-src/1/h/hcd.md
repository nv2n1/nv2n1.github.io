---
title: "hcd(1)"
name: "hcd"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hcd/"
description: "hcd – change working HFS directory"
---

<p>hcd – change working HFS directory</p> <h2>SYNOPSIS</h2>
<pre><code>hcd [hfs-path]</code></pre><h2>DESCRIPTION</h2>
<p><b>hcd</b> is used to change the notion of the &quot;current working directory&quot; for the current HFS volume. All subsequent HFS commands will interpret filenames relative to this directory, unless absolute pathnames are used.</p>
<p>If the argument pathname is omitted, <b>hcd</b> will change to the root of the current volume.</p> <h2>SEE ALSO</h2>
<p>hfsutils(1), hpwd(1), hls(1)</p> <h2>FILES</h2>
<p>$HOME/.hcwd</p> <h2>BUGS</h2>
<p>Although absolute pathnames can be given to <b>hcd</b>, the full pathname must match the current volume; it cannot specify a path for a different volume. Use <b>hvol</b> or <b>hmount</b> to change the current volume. (Each volume has its own independent current working directory.)</p> <h2>AUTHOR</h2>
<p>Robert Leslie &lt;rob@mars.org&gt;</p>
