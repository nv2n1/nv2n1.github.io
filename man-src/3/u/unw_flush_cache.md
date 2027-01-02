---
title: "unw_flush_cache(3)"
name: "unw_flush_cache"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_flush_cache/"
description: "unw_flush_cache – flush cached info"
---

<p>unw_flush_cache -- flush cached info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
void unw_flush_cache(unw_addr_space_t as, unw_word_t lo, unw_word_t hi);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_flush_cache() routine flushes all cached info as it relates to address range lo to hi (non-inclusive) in the target address space as. In addition, all info cached for address space as that is not tied to a particular code range is also flushed. For example, the address of the dynamic registration list is not tied to a code range and its cached value (if any) is flushed by a call to this routine. The address range specified by lo and hi should be understood as a hint: unw_flush_cache() may flush more information than requested, but <i>never</i> less. In other words, unw_flush_cache() may overflush, but not underflush.</p>
<p>As a special case, if arguments lo and hi are both 0, all information cached on behalf of address space as is flushed.</p> <h2>RETURN VALUE</h2>
<p>The unw_flush_cache() routine cannot fail and does not return a value.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>The unw_flush_cache() routine is thread safe as well as safe to use from a signal handler.</p> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_set_caching_policy(3libunwind) unw_set_cache_size(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
