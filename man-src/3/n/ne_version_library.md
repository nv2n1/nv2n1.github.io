---
title: "ne_version_library(3)"
name: "ne_version_library"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_version_library/"
description: "ne_version_match, ne_version_string, ne_version_library – library versioning"
---

<p>ne_version_match, ne_version_string, ne_version_library – library versioning</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_utils.h&gt;
int ne_version_match(int major, int minor);
const char *ne_version_string(void);
const char *ne_version_library(void);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_version_match</b> function returns zero if the library version is backwards-compatible with the version given in the <i>major</i> and <i>minor</i> parameters.</p>
<p>The <b>ne_version_string</b> function returns a string giving the library version and build information.</p>
<p>The <b>ne_version_library</b> function returns a string giving the library version number alone, for example &quot;0.37.0&quot;.</p> <h2>EXAMPLES</h2>
<p>To require a version of neon which is backwards-compatible with version 1.2.0:</p>
 <pre>if (ne_version_match(1, 2)) {
    printf(&quot;Library version out of date: 1.2 required, found %s.&quot;,
           ne_version_string());
    exit(1);
}</pre> <h2>HISTORY</h2>
<p>The <b>ne_version_library</b> function is available in neon 0.37.0 and later.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
