---
title: "strncat(3)"
name: "strncat"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strncat/"
description: "strncat – nonstring catenate"
---

<p>strncat – nonstring catenate</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;string.h&gt;  // see memory.h(3head)
char *strncat(size_t ssize;
              char *restrict dst, const char src[restrict ssize],
              size_t ssize);</code></pre><h2>DESCRIPTION</h2>
<p>This function appends at most <i>ssize</i> non-null bytes from the array pointed to by <i>src</i>, followed by a null character, to the end of the string pointed to by <i>dst</i>. <i>dst</i> must point to a string contained in a buffer that is large enough, that is, the buffer size must be at least <i>strlen(dst) + strnlen(src, ssize) + 1</i>.</p>
<p>It is equivalent to</p>

<pre>stpcpy(mempcpy(strnul(dst), src, strnlen(src, ssize)), &quot;&quot;), dst
</pre><h2>RETURN VALUE</h2>
<p><b>strncat</b>() returns <i>dst</i>.</p> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>strncat ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>C11, POSIX.1-2008.</p> <h2>HISTORY</h2>
<p>POSIX.1-2001, C89, SVr4, 4.3BSD.</p> <h2>CAVEATS</h2>
<p>The name of this function is confusing:</p>
<dl> 
<dt>•</dt> 
<dd>It has no relation to <b><a href="/docs/linux/man/3-strncpy/">strncpy</a></b>(3).</dd> 
<dt>•</dt> 
<dd>It doesn't truncate the input nonstring.</dd>
</dl>
<p>If the destination buffer does not already contain a string, or is not large enough, the behavior is undefined. See <b>_FORTIFY_SOURCE</b> in <b><a href="/docs/linux/man/7-feature_test_macros/">feature_test_macros</a></b>(7).</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdcountof.h&gt;
#include &lt;stdio.h&gt;
#include &lt;string.h&gt;
#include &lt;utmp.h&gt;
void print_ut_user(struct utmp *ut);
void
print_ut_user(struct utmp *ut)
{
	char  buf[countof(ut-&gt;ut_user) + 1];
	strcpy(buf, &quot;&quot;);
	strncat(buf, ut-&gt;ut_user, countof(ut-&gt;ut_user));
	puts(buf);
}
</pre><h2>SEE ALSO</h2>
<p><b>memory.h</b>(3head), <b>string_copying</b>(7)</p>
