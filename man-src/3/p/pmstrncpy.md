---
title: "pmstrncpy(3)"
name: "pmstrncpy"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmstrncpy/"
description: "pmstrncpy – safe string copy"
---

<p><b>pmstrncpy</b> - safe string copy</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmstrncpy(char *<i>dest</i>, size_t <i>destlen</i>, char *<i>src</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmstrncpy</b> is safe string copying routine with semantics similar to <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3).</p>
<p>The main differences between <b>pmstrncpy</b> and <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) are:</p>
<ul> <li><i>src</i> must be null-byte terminated for <b>pmstrncpy</b></li> <li><b>pmstrncpy</b> ensures that <i>dest</i> is null-byte terminated, even when <i>src</i> is larger than <i>destlen</i>; this may result in truncated copying of <i>src</i></li> <li>when <i>src</i> is shorter than <i>destlen</i> <b>pmstrncpy</b> does not null-byte fill the remainder of <i>dest</i> after <i>src</i> has been copied and null-byte terminated</li> <li>the length argument has the same semantics for <b>pmstrncpy</b> and <b>pmstrncat</b>(3), unlike <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) and <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3).</li> <li>the return value from <b>pmstrncpy</b> is useful</li> <li>the order of the arguments for <b>pmstrncpy</b> has been <i>deliberately</i> changed from the order of the arguments for <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) to avoid accidental misuse that a compiler can easily detect</li>
</ul>
<p>On success, <b>pmstrncpy</b> returns 0, else -1 indicates that <i>src</i> is too big and the result been truncated to ensure <i>dest</i> has not been overrun.</p> <h2>HISTORY</h2>
<p><b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) first appeared in Edition 7 AT&amp;T Unix around 1979. It was specifically crafted to copy file names from component names from on-disk directory entries that were of a fixed maximum size and may have zero, one or more trailing null-bytes</p>
<p>The subsequent attempts to use <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3) for more generally string copying operations has been fraught with abuse and security issues; <b>pmstrncpy</b> is an attempt to address these problems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmstrncat</b>(3), <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) and <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3).</p>
