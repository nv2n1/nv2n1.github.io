---
title: "libwget-dns-caching(3)"
name: "libwget-dns-caching"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-dns-caching/"
description: "libwget-dns-caching – DNS caching"
---

<p>libwget-dns-caching – DNS caching</p> <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct cache_entry struct wget_dns_cache_st</p><h3>Functions</h3><pre><code>int wget_dns_cache_init (wget_dns_cache **cache)
void wget_dns_cache_free (wget_dns_cache **cache)
struct addrinfo * wget_dns_cache_get (wget_dns_cache *cache, const char *host, uint16_t port)
int wget_dns_cache_add (wget_dns_cache *cache, const char *host, uint16_t port, struct addrinfo **addrinfo)</code></pre><h2>Detailed Description</h2>
<p>DNS cache management functions.</p> <h2>Function Documentation</h2> <h3>int wget_dns_cache_init (wget_dns_cache ** cache)</h3>
<p><b>Parameters</b></p>
<p><i>cache</i> Pointer to return newly allocated and initialized wget_dns_cache instance</p>
<p><b>Returns</b></p>
<p>WGET_E_SUCCESS if OK, WGET_E_MEMORY if out-of-memory or WGET_E_INVALID if the mutex initialization failed.</p>
<p>Allocates and initializes a wget_dns_cache instance.</p> <h3>void wget_dns_cache_free (wget_dns_cache ** cache)</h3>
<p><b>Parameters</b></p>
<p><i>[in/out]</i> cache Pointer to wget_dns_cache instance that will be freed and NULLified.</p>
<p>Free the resources allocated by <b>wget_dns_cache_init()</b>.</p> <h3>struct addrinfo * wget_dns_cache_get (wget_dns_cache * cache, const char * host, uint16_t port)</h3>
<p><b>Parameters</b></p>
<p><i>cache</i> A wget_dns_cache instance, created by <b>wget_dns_cache_init()</b>.
<br/>
<i>host</i> Hostname to look up
<br/>
<i>port</i> Port to look up</p>
<p><b>Returns</b></p>
<p>The cached addrinfo structure or NULL if not found</p> <h3>int wget_dns_cache_add (wget_dns_cache * cache, const char * host, uint16_t port, struct addrinfo ** addrinfo)</h3>
<p><b>Parameters</b></p>
<p><i>cache</i> A wget_dns_cache instance, created by <b>wget_dns_cache_init()</b>.
<br/>
<i>host</i> Hostname part of the key
<br/>
<i>port</i> Port part of the key
<br/>
<i>[in/out]</i> addrinfo Addrinfo structure to cache, returns cached addrinfo</p>
<p><b>Returns</b></p>
<p>WGET_E_SUCCESS on success, else a WGET_E_* error value</p>
<p>This functions adds addrinfo to the given DNS cache cache.</p>

<p>If an entry for [host,port] already exists, addrinfo is free'd and replaced by the cached entry. Do not free addrinfo yourself - this will be done when the whole cache is freed.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
