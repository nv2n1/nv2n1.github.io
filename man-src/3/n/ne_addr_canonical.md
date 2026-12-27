---
title: "ne_addr_canonical(3)"
name: "ne_addr_canonical"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_addr_canonical/"
description: "ne_addr_resolve, ne_addr_result, ne_addr_first, ne_addr_next, ne_addr_error, ne_addr_canonical, ne_addr_destroy – functions to resolve hostnames to addresses"
---

<p>ne_addr_resolve, ne_addr_result, ne_addr_first, ne_addr_next, ne_addr_error, ne_addr_canonical, ne_addr_destroy – functions to resolve hostnames to addresses</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_socket.h&gt;
ne_sock_addr *ne_addr_resolve(const char *hostname, int flags);
int ne_addr_result(const ne_sock_addr *addr);
const ne_inet_addr *ne_addr_first(ne_sock_addr *addr);
const ne_inet_addr *ne_addr_next(ne_sock_addr *addr);
char *ne_addr_error(const ne_sock_addr *addr, char *buffer, size_t bufsiz);
const char *ne_addr_canonical(const ne_sock_addr *addr);
void ne_addr_destroy(ne_sock_addr *addr);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_addr_resolve</b> function resolves the given <i>hostname</i>, returning an <b>ne_sock_addr</b> object representing the address (or addresses) associated with the hostname. The <i>flags</i> parameter should be zero, or if NE_ADDR_CANON used, the canonical name for the hostname will be determined.</p>
<p>The <i>hostname</i> passed to <b>ne_addr_resolve</b> can be a DNS hostname (e.g. &quot;www.example.com&quot;) or an IPv4 dotted quad (e.g. &quot;192.0.34.72&quot;); or, on systems which support IPv6, an IPv6 hex address, which may be enclosed in brackets, e.g. &quot;[::1]&quot;.</p>
<p>To determine whether the hostname was successfully resolved, the <b>ne_addr_result</b> function is used, which returns non-zero if an error occurred. If an error did occur, the <b>ne_addr_error</b> function can be used, which will copy the error string into a given <i>buffer</i> (of size <i>bufsiz</i>).</p>
<p>The functions <b>ne_addr_first</b> and <b>ne_addr_next</b> are used to retrieve the Internet addresses associated with an address object which has been successfully resolved. <b>ne_addr_first</b> returns the first address; <b>ne_addr_next</b> returns the next address after the most recent call to <b>ne_addr_next</b> or <b>ne_addr_first</b>, or NULL if there are no more addresses. The <b>ne_inet_addr</b> pointer returned by these functions can be passed to <b>ne_sock_connect</b> to connect a socket.</p>
<p>If the NE_ADDR_CANON flag was used with <b>ne_addr_resolve</b>, the canonical hostname can be retrieved using <b>ne_addr_canonical</b>.</p>
<p>After the address object has been used, it should be destroyed using <b>ne_addr_destroy</b>.</p> <h2>RETURN VALUE</h2>
<p><b>ne_addr_resolve</b> returns a pointer to an address object, and never NULL. <b>ne_addr_error</b> returns the <i>buffer</i> parameter.</p> <h2>EXAMPLES</h2>
<p>The code below prints out the set of addresses associated with the hostname www.google.com.</p>
 <pre>ne_sock_addr *addr;
char buf[256];
addr = ne_addr_resolve(&quot;www.google.com&quot;, 0);
if (ne_addr_result(addr)) {
    printf(&quot;Could not resolve www.google.com: %s\n&quot;,
           ne_addr_error(addr, buf, sizeof buf));
} else {
    const ne_inet_addr *ia;
    printf(&quot;www.google.com:&quot;);
    for (ia = ne_addr_first(addr); ia != NULL; ia = ne_addr_next(addr)) {
        printf(&quot; %s&quot;, ne_iaddr_print(ia, buf, sizeof buf));
    }
    putchar('\n');
}
ne_addr_destroy(addr);</pre> <h2>HISTORY</h2>
<p><b>ne_addr_canonical</b> was added in neon 0.30.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_iaddr_print/">ne_iaddr_print</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
