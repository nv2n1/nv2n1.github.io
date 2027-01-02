---
title: "hare-cache(1)"
name: "hare-cache"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hare-cache/"
description: "hare-cache – inspect and manage the build cache"
---

<p>hare-cache – inspect and manage the build cache</p> <h2>SYNOPSIS</h2>
<pre><code>hare cache [-hc]</code></pre><h2>DESCRIPTION</h2>
<p><b>hare cache</b> provides tools to manage the build cache. If no options are supplied, the path and disk usage of the cache are printed.</p> <h2>OPTIONS</h2>
<p><b>-h</b></p>
<p>Print the help text.</p>
<p><b>-c</b></p>
<p>Clear the cache.</p> <h2>ENVIRONMENT</h2>
<p>The following environment variables affect <b>hare cache</b>'s execution:</p>

<table> <tr> <td><b>HARECACHE</b></td> <td>The path to the build cache. Defaults to <b>$XDG_CACHE_HOME/hare</b>, or <b>~/.cache/hare</b> if <b>$XDG_CACHE_HOME</b> isn't set.</td> </tr>
</table>
 <h2>SEE ALSO</h2>
<p><b>hare-build</b>(1), <b>hare-run</b>(1), <b>hare-test</b>(1)</p>
