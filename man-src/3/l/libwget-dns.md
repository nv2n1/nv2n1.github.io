---
title: "libwget-dns(3)"
name: "libwget-dns"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-dns/"
description: "libwget-dns – DNS resolver functions"
---

<p>libwget-dns – DNS resolver functions</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct wget_dns_stats_data struct wget_dns_st</p><h3>Functions</h3><pre><code>INITIALIZER (dns_init)
int wget_dns_init (wget_dns **dns)
void wget_dns_free (wget_dns **dns)
void wget_dns_set_timeout (wget_dns *dns, int timeout)
void wget_dns_set_cache (wget_dns *dns, wget_dns_cache *cache)
wget_dns_cache * wget_dns_get_cache (wget_dns *dns)
int wget_dns_cache_ip (wget_dns *dns, const char *ip, const char *name, uint16_t port)
struct addrinfo * wget_dns_resolve (wget_dns *dns, const char *host, uint16_t port, int family, int preferred_family)
void wget_dns_freeaddrinfo (wget_dns *dns, struct addrinfo **addrinfo)
void wget_dns_set_stats_callback (wget_dns *dns, wget_dns_stats_callback *fn, void *ctx)</code></pre><h2>Detailed Description</h2>
<p>DNS Resolver functions.</p> <h2>Function Documentation</h2> <h3>int wget_dns_init (wget_dns ** dns)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> Pointer to return newly allocated and initialized wget_dns instance</p>
<p><b>Returns</b></p>
<p>WGET_E_SUCCESS if OK, WGET_E_MEMORY if out-of-memory or WGET_E_INVALID if the mutex initialization failed.</p>
<p>Allocates and initializes a wget_dns instance. dns may be NULL for the purpose of initializing the global structures.</p> <h3>void wget_dns_free (wget_dns ** dns)</h3>
<p><b>Parameters</b></p>
<p><i>[in/out]</i> dns Pointer to wget_dns instance that will be freed and NULLified.</p>
<p>Free the resources allocated by <b>wget_dns_init()</b>. dns may be NULL for the purpose of freeing the global structures.</p> <h3>void wget_dns_set_timeout (wget_dns * dns, int timeout)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> The wget_dns instance to set the timeout
<br/>
<i>timeout</i> The timeout value.</p>
<p>Set the timeout (in milliseconds) for the DNS queries.</p>

<p>This is the maximum time to wait until we get a response from the server.</p>

<p>Warning: For standard getaddrinfo() a timeout can't be set in a portable way. So this functions currently is a no-op.</p>

<p>The following two values are special:</p>

<ul> <li>0: No timeout, immediate.</li> <li>-1: Infinite timeout. Wait indefinitely.</li>
</ul> <h3>void wget_dns_set_cache (wget_dns * dns, wget_dns_cache * cache)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> A wget_dns instance, created by <b>wget_dns_init()</b>.
<br/>
<i>cache</i> A wget_dns_cache instance</p>
<p>Enable or disable DNS caching for the DNS instance provided.</p>

<p>The DNS cache is kept internally in memory, and is used in <b>wget_dns_resolve()</b> to speed up DNS queries.</p> <h3>wget_dns_cache * wget_dns_get_cache (wget_dns * dns)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> A wget_dns instance, created by <b>wget_dns_init()</b>.</p>
<p><b>Returns</b></p>
<p>1 if DNS caching is enabled, 0 otherwise.</p>
<p>Tells whether DNS caching is enabled or not.</p>

<p>You can enable and disable DNS caching with wget_dns_set_caching().</p> <h3>int wget_dns_cache_ip (wget_dns * dns, const char * ip, const char * name, uint16_t port)</h3>
<p><b>Parameters</b></p>
<p><i>ip</i> IP address of name
<br/>
<i>name</i> Domain name, part of the cache's lookup key
<br/>
<i>port</i> Port number, part of the cache's lookup key</p>
<p><b>Returns</b></p>
<p>0 on success, &lt; 0 on error</p>
<p>Assign an IP address to the name+port key in the DNS cache. The name should be lowercase.</p> <h3>struct addrinfo * wget_dns_resolve (wget_dns * dns, const char * host, uint16_t port, int family, int preferred_family)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> A wget_dns instance, created by <b>wget_dns_init()</b>.
<br/>
<i>host</i> Hostname
<br/>
<i>port</i> TCP destination port
<br/>
<i>family</i> Protocol family AF_INET or AF_INET6
<br/>
<i>preferred_family</i> Preferred protocol family AF_INET or AF_INET6</p>
<p><b>Returns</b></p>
<p>A struct addrinfo structure (defined in libc's &lt;netdb.h&gt;). Must be freed by the caller with <b>wget_dns_freeaddrinfo()</b><b>.</b></p>
<p>Resolve a host name into its IPv4/IPv6 address.</p>

<p><b>family</b>: Desired address family for the returned addresses. This will typically be AF_INET or AF_INET6, but it can be any of the values defined in &lt;socket.h&gt;. Additionally, AF_UNSPEC means you don't care: it will return any address family that can be used with the specified host and port. If <b>family</b> is different than AF_UNSPEC and the specified family is not found, <i>that's an error condition</i> and thus <b>wget_dns_resolve()</b> will return NULL.</p>

<p><b>preferred_family</b>: Tries to resolve addresses of this family if possible. This is only honored if <b>family</b> (see point above) is AF_UNSPEC.</p>

<p>The returned addrinfo structure must be freed with <b>wget_dns_freeaddrinfo()</b><b>.</b></p> <h3>void wget_dns_freeaddrinfo (wget_dns * dns, struct addrinfo ** addrinfo)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> A wget_dns instance, created by <b>wget_dns_init()</b>.
<br/>
<i>[in/out]</i> addrinfo Value returned by c</p>
<p>Release addrinfo, previously returned by <b>wget_dns_resolve()</b><b>. If the underlying </b>dns<b> uses caching, just the reference/pointer is set to NULL.</b></p> <h3>void wget_dns_set_stats_callback (wget_dns * dns, wget_dns_stats_callback * fn, void * ctx)</h3>
<p><b>Parameters</b></p>
<p><i>dns</i> A wget_dns instance, created by <b>wget_dns_init()</b>.
<br/>
<i>fn</i> A wget_dns_stats_callback callback function to receive resolve statistics data
<br/>
<i>ctx</i> Context data given to fn</p>
<p>Set callback function to be called once DNS statistics for a host are collected</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
