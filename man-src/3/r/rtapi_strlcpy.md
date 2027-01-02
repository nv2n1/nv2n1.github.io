---
title: "rtapi_strlcpy(3)"
name: "rtapi_strlcpy"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_strlcpy/"
description: "rtapi_strlcpy – RTAPI string manipulation functions"
---

<p>rtapi_strlcpy – RTAPI string manipulation functions</p>
 <h2>SYNTAX</h2>
<p>#include &lt;rtapi_string.h&gt;</p>
<p>size_t rtapi_strlcpy(char *dst, const char *src, size_t sz); #define rtapi_strxcpy(dst, src) ... size_t rtapi_strlcat(char *dst, const char *src, size_t sz); #define rtapi_strxcat(dst, src) ...</p>
 <h2>DESCRIPTION</h2>
<p>rtapi_strlcpy will copy at most 'sz' chars from 'src' to 'dst'. Always leaves 'dst' NUL-terminated except if sz is 0.</p>
<p>rtapi_strxcpy(dst, src) checks that dst is an array with known size, and calls rtapi_strlcpy(dst, src, sizeof(dst)). If it is not an array with a known size, it is a (possibly cryptic!) syntax error.</p>
<p>rtapi_strlcat will append characters from 'src' to 'dst', stopping when the end of 'src' is reached, or 'dst' uses 'sz' bytes of storage including the trialing nul.</p>
<p>rtapi_strxcat(dst, src) checks that dst is an array with known size, and calls rtapi_strlcat(dst, src, sizeof(dst)). If it is not an array with a known size, it is a (possibly cryptic!) syntax error.</p>
 <h2>RETURN VALUE</h2>
<p>The total length of the string strlcpy or strlcat tried to create. For strlcpy() that means the length of src. If the return value is greater than or equal to sz, the result was truncated.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-strlcpy/">strlcpy</a>(3bsd), <a href="/docs/linux/man/3-strlcat/">strlcat</a>(3bsd)</p>
