---
title: "unw_destroy_addr_space(3)"
name: "unw_destroy_addr_space"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_destroy_addr_space/"
description: "unw_destroy_addr_space – destroy unwind address space"
---

<p>unw_destroy_addr_space -- destroy unwind address space</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
void unw_destroy_addr_space(unw_addr_space_t as);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_destroy_addr_space() routine destroys the address space specified by argument as and thereby releases all associated resources (such as memory).</p>
<p>Applications must not destroy the local address space unw_local_addr_space. Attempting to do so results in undefined behavior (e.g., the application may crash).</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_create_addr_space(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
