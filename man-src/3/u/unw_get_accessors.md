---
title: "unw_get_accessors(3)"
name: "unw_get_accessors"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_get_accessors/"
description: "unw_get_accessors – get pointer to accessor call-backs"
---

<p>unw_get_accessors -- get pointer to accessor call-backs</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
unw_accessors_t *unw_get_accessors(unw_addr_space_t as);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_get_accessors() routine returns a pointer to a unw_accessors_t structure, which contains the callback routines that were specified when address space as was created (see unw_create_addr_space(3libunwind)). The returned pointer is guaranteed to remain valid until address space as is destroyed by a call to unw_destroy_addr_space(3libunwind).</p>
<p>Note that unw_get_accessors() can be used to retrieve the callback routines for the local address space unw_local_addr_space.</p> <h2>RETURN VALUE</h2>
<p>The unw_get_accessors() routine cannot fail and always returns a valid (non-NULL) pointer to an unw_accessors_t structure.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>The unw_get_accessors() routine is thread safe as well as safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_create_addr_space(3libunwind), unw_destroy_addr_space(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
