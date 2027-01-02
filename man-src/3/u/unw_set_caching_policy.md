---
title: "unw_set_caching_policy(3)"
name: "unw_set_caching_policy"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unw_set_caching_policy/"
description: "unw_set_caching_policy – set unwind caching policy"
---

<p>unw_set_caching_policy -- set unwind caching policy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libunwind.h&gt;
int unw_set_caching_policy(unw_addr_space_t as, unw_caching_policy_t policy);</code></pre><h2>DESCRIPTION</h2>
<p>The unw_set_caching_policy() routine sets the caching policy of address space as to the policy specified by argument policy. The policy argument can take one of three possible values:</p>
<dl> 
<dt>UNW_CACHE_NONE</dt> 
<dd>Turns off caching completely. This also implicitly flushes the contents of all caches as if unw_flush_cache() had been called.</dd> 
<dt>UNW_CACHE_GLOBAL</dt> 
<dd>Enables caching using a global cache that is shared by all threads. If global caching is unavailable or unsupported, libunwind may fall back on using a per-thread cache, as if UNW_CACHE_PER_THREAD had been specified.</dd> 
<dt>UNW_CACHE_PER_THREAD</dt> 
<dd>Enables caching using thread-local caches. If a thread-local caching are unavailable or unsupported, libunwind may fall back on using a global cache, as if UNW_CACHE_GLOBAL had been specified.</dd>
</dl>
<p>If caching is enabled, an application must be prepared to make appropriate calls to unw_flush_cache() whenever the target changes in a way that could affect the validity of cached information. For example, after unloading (removing) a shared library, unw_flush_cache() would have to be called (at least) for the address-range that was covered by the shared library.</p>
<p>For address spaces created via unw_create_addr_space(3libunwind), caching is turned off by default. For the local address space unw_local_addr_space, caching is turned on by default.</p> <h2>RETURN VALUE</h2>
<p>On successful completion, unw_set_caching_policy() returns 0. Otherwise the negative value of one of the error-codes below is returned.</p> <h2>THREAD AND SIGNAL SAFETY</h2>
<p>unw_set_caching_policy() is thread-safe but <i>not</i> safe to use from a signal handler.</p> <h2>ERRORS</h2>
<dl> 
<dt>UNW_ENOMEM</dt> 
<dd>The desired caching policy could not be established because the application is out of memory.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libunwind(3libunwind), unw_create_addr_space(3libunwind), unw_set_cache_size(3libunwind), unw_flush_cache(3libunwind)</p> <h2>AUTHOR</h2>
<p>David Mosberger-Tang <br/> Email: <b>dmosberger@gmail.com</b> <br/> WWW: <b>http://www.nongnu.org/libunwind/</b>.</p>
