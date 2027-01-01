---
title: "pmstrncat(3)"
name: "pmstrncat"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmstrncat/"
description: "pmstrncat – safe string concatenation"
---

<p><b>pmstrncat</b> - safe string concatenation</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmstrncat(char *<i>dest</i>, size_t <i>destlen</i>, char *<i>src</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmstrncat</b> is safe string concatenation routine with semantics similar to <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3).</p>
<p>The main differences between <b>pmstrncat</b> and <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) are:</p>
<ul> <li><i>src</i> must be null-byte terminated for <b>pmstrncat</b></li> <li><i>destlen</i> is the length of the destination buffer (<i>dest</i>) for <b>pmstrncat,</b> not the maximum number of non-null bytes to copy from <i>src</i> as it is for <b>strncat</b></li> <li>the length argument has the same semantics for <b>pmstrncat</b> and <b>pmstrncpy</b>(3), unlike <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) and <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3).</li> <li>the return value from <b>pmstrncat</b> is useful</li> <li>the order of the arguments for <b>pmstrncat</b> has been <i>deliberately</i> changed from the order of the arguments for <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) to avoid accidental misuse that a compiler can easily detect</li>
</ul>
<p>On success, <b>pmstrncat</b> returns 0, else -1 indicates that <i>src</i> is too big and the result been truncated to ensure <i>dest</i> has not been overrun.</p> <h2>HISTORY</h2>
<p><b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) first appeared in Edition 7 AT&amp;T Unix around 1979. It was specifically crafted to construct file pathnames (which needed to be null-byte terminated) from component names from on-disk directory entries that were of a fixed maximum size and may have zero, one or more trailing null-bytes</p>
<p>The subsequent attempts to use <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) for more generally string concatenation operations has been fraught with abuse and security issues; <b>pmstrncat</b> is an attempt to address these problems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmstrncpy</b>(3), <b><a href="/docs/linux/man/3-strncat/">strncat</a></b>(3) and <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3).</p>
