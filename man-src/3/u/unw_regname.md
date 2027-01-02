---
title: "unw_regname(3)"
name: "unw_regname"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_regname/"
description: "unw_regname – get register name"
---

<p>unw_regname -- get register name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
const char *unw_regname(unw_regnum_t regnum);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_regname() routine returns a printable name for register regnum. If regnum is an invalid or otherwise unrecognized register number, a string consisting of three question marks is returned. The returned string is statically allocated and therefore guaranteed to remain valid until the application terminates.</p> <h2>RETURN VALUE</h2>
<p>The unw_regname() routine cannot fail and always returns a valid (non-NULL) string.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>The unw_regname() routine is thread safe as well as safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
