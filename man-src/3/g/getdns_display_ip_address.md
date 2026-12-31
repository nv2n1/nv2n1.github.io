---

title: "getdns_display_ip_address(3)"
name: "getdns_display_ip_address"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_display_ip_address/"
description: "getdns_display_ip_address – convert an getdns ip address to string"
---

<p><b>getdns_display_ip_address</b> -- convert an getdns ip address to string</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;
char *
getdns_display_ip_address (const getdns_bindata *ipv4_or_ipv6_addr)</code></pre><h2>DESCRIPTION</h2>
<p>This helper function returns a nicely formatted string representation of the IPv4 or IPv6 address. The length of the bindata is used to determine whether the address is IPv4 or IPv6.</p>

<p><i>ipv4_or_ipv6_addr</i> bindata of the address to print</p>
 <h2>RETURN VALUES</h2>
<p>Returns a string representation of the IP address (allocated using the system allocator - malloc), the caller is responsible for freeing the storage using free().</p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3)</p>
