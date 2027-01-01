---
title: "cxl-wait-sanitize(1)"
name: "cxl-wait-sanitize"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cxl-wait-sanitize/"
description: "cxl-wait-sanitize – wait for a sanitize operation to complete"
---

<p>cxl-wait-sanitize – wait for a sanitize operation to complete</p> <h2>SYNOPSIS</h2>
<pre><code>cxl wait-sanitize &lt;mem0&gt; [&lt;mem1&gt;..&lt;memN&gt;] [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>A sanitize operation can take several seconds to complete. Block and wait for the sanitize operation to complete.</p> <h2>EXAMPLE</h2> <pre># cxl wait-sanitize mem0
sanitize completed on 1 mem device</pre> <h2>OPTIONS</h2>
<p>-b, --bus=</p>
<p>Restrict the operation to the specified bus.</p>
<p>-t, --timeout</p>
<p>Milliseconds to wait before timing out and returning. Defaults to infinite.</p>
<p>-v, --verbose</p>
<p>Emit more debug messages</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2016 - 2022, Intel Corporation. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p>cxl-list(1),</p>
