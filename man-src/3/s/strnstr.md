---
title: "strnstr(3)"
name: "strnstr"
section: "3"
letter: "s"
url: "/docs/linux/man/3-strnstr/"
description: "strnstr – locate a substring in a string"
---

<p><code>strnstr</code> – locate a substring in a string</p> <h2>LIBRARY</h2>
<p>library “libbsd”</p> <h2>SYNOPSIS</h2>
<pre><code>#include
    &lt;string.h&gt; (See libbsd(7)
    for include usage.)
  
  char *
  
  strnstr(const
    char *big, const char
    *little, size_t
    len);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>strnstr</code>() function locates the first occurrence of the null-terminated string <var>little</var> in the string <var>big</var>, where not more than <var>len</var> characters are searched. Characters that appear after a ‘<code>\0</code>’ character are not searched. Since the <code>strnstr</code>() function is a FreeBSD specific API, it should only be used when portability is not a concern.</p> <h2>RETURN VALUES</h2>
<p>If <var>little</var> is an empty string, <var>big</var> is returned; if <var>little</var> occurs nowhere in <var>big</var>, <code>NULL</code> is returned; otherwise a pointer to the first character of the first occurrence of <var>little</var> is returned.</p> <h2>EXAMPLES</h2>
<p>The following sets the pointer <var>ptr</var> to <code>NULL</code>, because only the first 4 characters of <var>largestring</var> are searched:</p> <pre>const char *largestring = &quot;Foo Bar Baz&quot;;
const char *smallstring = &quot;Bar&quot;;
char *ptr;

ptr = strnstr(largestring, smallstring, 4);</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-strstr/">strstr</a>(3), <a href="/docs/linux/man/3-strcasestr/">strcasestr</a>(3), <a href="/docs/linux/man/3-memchr/">memchr</a>(3), <a href="/docs/linux/man/3-memmem/">memmem</a>(3), <a href="/docs/linux/man/3-strchr/">strchr</a>(3), <a href="/docs/linux/man/3-strcspn/">strcspn</a>(3), <a href="/docs/linux/man/3-strpbrk/">strpbrk</a>(3), <a href="/docs/linux/man/3-strrchr/">strrchr</a>(3), <a href="/docs/linux/man/3-strsep/">strsep</a>(3), <a href="/docs/linux/man/3-strspn/">strspn</a>(3), <a href="/docs/linux/man/3-strtok/">strtok</a>(3), <a href="/docs/linux/man/3-wcsstr/">wcsstr</a>(3)</p> <h2>HISTORY</h2>
<p>The <code>strnstr</code>() function originated in FreeBSD.</p>
