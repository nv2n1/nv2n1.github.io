---
title: "wcslcpy(3)"
name: "wcslcpy"
section: "3"
letter: "w"
url: "/docs/linux/man/3-wcslcpy/"
description: "wcslcat, wcslcpy – wide character string manipulation operations"
---

<p><code>wcslcat</code>, <code>wcslcpy</code>, – wide character string manipulation operations</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;wchar.h&gt;
    (See libbsd(7) for include usage.)
  
  size_t
  
  wcslcat(wchar_t
    *s1, const wchar_t
    *s2, size_t n);
size_t
  
  wcslcpy(wchar_t
    *s1, const wchar_t
    *s2, size_t n);</code></pre><h2>DESCRIPTION</h2>
<p>The functions implement string manipulation operations over wide character strings. For a detailed description, refer to documents for the respective single-byte counterpart, such as <a href="/docs/linux/man/3-strlcpy/">strlcpy</a>(3bsd).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-strlcat/">strlcat</a>(3bsd), <a href="/docs/linux/man/3-strlcpy/">strlcpy</a>(3bsd).</p> <h2>STANDARDS</h2>
<p><code>wcslcat</code>() and <code>wcslcpy</code>(), which are BSD extensions.</p> <h2>HISTORY</h2>
<p>The <code>wcslcpy</code>() and <code>wcslcat</code>() functions first appeared in OpenBSD 3.8, NetBSD 1.6, FreeBSD 5.0 and DragonFly 2.1.</p>
