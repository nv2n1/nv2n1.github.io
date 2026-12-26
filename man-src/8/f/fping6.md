---
title: "fping6(8)"
name: "fping6"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fping6/"
description: "fping6 – backwards compatibility with fping below version 4.0"
---

<p>fping6 – backwards compatibility with fping below version 4.0</p> <h2>SYNOPSIS</h2>
<pre><code>fping6 [ options ] [ systems... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>fping6</b> is a backwards-compatibility symbolic link to <b>fping</b> solely for the purpose to be able to specify Smokeping remote configurations which work on systems with fping ≥ 4.0 as well as on systems with fping &lt; 4.0.</p>
<p>Please do <i>not</i> use fping in in scripts or configurations which don't require it for backwards-compatibility with older fping versions. It will vanish as soon as it's no more required in setups as mentioned above.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-fping/">fping</a>(8)</p> <h2>AUTHOR</h2>
<p>This man page was written by Axel Beckert &lt;abe@debian.org&gt; for the Debian Project, but may be used by others.</p>
