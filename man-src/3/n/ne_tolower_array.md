---
title: "ne_tolower_array(3)"
name: "ne_tolower_array"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_tolower_array/"
description: "ne_strlower, ne_tolower, ne_tolower_array – convert string or characters to lower-case"
---

<p>ne_strlower, ne_tolower, ne_tolower_array – convert string or characters to lower-case</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_string.h&gt;
const unsigned char *ne_tolower_array(void);
#define ne_tolower(c) (...)
char *ne_strlower(char *str);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_strlower</b> function modifies every character in the <i>str</i> parameter to lower-case equivalent in-place, and returns <i>str</i>.</p>
<p>The <b>ne_tolower</b> macro returns a lower-case equivalent of <b>char</b> <i>c</i>. The <b>ne_tolower_array</b> returns a character mapping table which is an implementation detail of this macro.</p>
<p>All the above operate on ASCII characters, independent of the locale.</p> <h2>RETURN VALUE</h2>
<p><b>ne_strlower</b> returns the <i>str</i> parameter.</p> <h2>HISTORY</h2>
<p>The <b>ne_strlower</b> function is available in neon 0.37.0 and later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_strdup/">ne_strdup</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
