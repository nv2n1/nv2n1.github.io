---
title: "ne_shave(3)"
name: "ne_shave"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_shave/"
description: "ne_shave – trim whitespace from a string"
---

<p>ne_shave – trim whitespace from a string</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
char *ne_shave(char *str, const char *whitespace);</code></pre><h2>DESCRIPTION</h2>
<p><b>ne_shave</b> returns a portion of <i>str</i> with any leading or trailing characters in the <i>whitespace</i> array removed. <i>str</i> may be modified. Note that the return value may not be equal to <i>str</i>.</p> <h2>EXAMPLES</h2>
<p>The following code segment will output &quot;fish&quot;:</p>
 <pre>char s[] = &quot;.!.fish!.!&quot;;
puts(ne_shave(s, &quot;.!&quot;));</pre> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
