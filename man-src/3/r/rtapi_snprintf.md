---
title: "rtapi_snprintf(3)"
name: "rtapi_snprintf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rtapi_snprintf/"
description: "rtapi_snprintf, rtapi_vsnprintf – Perform snprintf-like string formatting"
---

<p>rtapi_snprintf, rtapi_vsnprintf – Perform snprintf-like string formatting</p>
 <h2>SYNTAX</h2>
<p> <br/> int rtapi_snprintf(char *<i>buf</i>, unsigned long int <i>size</i>, const char *<i>fmt</i>, <i>...</i>)</p>

<p> <br/> int rtapi_vsnprintf(char *<i>buf</i>, unsigned long int <i>size</i>, const char *<i>fmt</i>, va_list <i>apfB)</i></p>
 <h2>ARGUMENTS</h2>
<p>As for <i><a href="/docs/linux/man/3-snprintf/">snprintf</a>(3)</i> or <i><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a>(3)</i>.</p>
 <h2>DESCRIPTION</h2>
<p>These functions work like the standard C printf functions, except that a reduced set of formatting operations are supported.</p>
<p>In particular: formatting of long long values is not supported. Formatting of floating-point values is done as though with %A even when other formats like %f are specified.</p>
 <h2>REALTIME CONSIDERATIONS</h2>
<p>May be called from non-realtime, init/cleanup, and realtime code.</p>
 <h2>RETURN VALUE</h2>
<p>The number of characters written to <i>buf</i>.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-printf/">printf</a>(3)</b></p>
