---

title: "getdns_convert_fqdn_to_dns_name(3)"
name: "getdns_convert_fqdn_to_dns_name"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getdns_convert_fqdn_to_dns_name/"
description: "getdns_convert, getdns_convert_dns_name_to_fqdn, getdns_convert_fqdn_to_dns_name – convert dname between presentation- and wire-format"
---

<p><b>getdns_convert,</b> <b>getdns_convert_dns_name_to_fqdn,</b> <b>getdns_convert_fqdn_to_dns_name</b> -- convert dname between presentation- and wire-format</p>
 <h2>LIBRARY</h2>
<p>DNS Resolver library (libgetdns, -lgetdns)</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;getdns.h&gt;</code></pre><p>getdns_return_t getdns_convert_dns_name_to_fqdn (const getdns_bindata *dns_name_wire_fmt,</p><pre><code>char **fqdn_as_string)</code></pre><p>getdns_return_t getdns_convert_fqdn_to_dns_name (char *fqdn_as_string,</p><pre><code>const getdns_bindata **dns_name_wire_fmt)</code></pre><h2>DESCRIPTION</h2>
<p>Names in DNS fields are stored in a fashion very different from the normal presentation format normally used in applications. The DNS format is described in the first paragraph in Section 3.1 of RFC 1035; the presentation format here is a null-terminated string with interior dots. These helper functions only work with names in the DNS format that are not compressed. They are useful for converting domain names in the replies_tree to and from the FQDN presentation format.</p>
<p>getdns_convert_dns_name_to_fqdn() converts a domain name in DNS format to the presentation format. For example, the hex sequence 03 77 77 77 07 65 78 61 6d 70 6c 65 03 63 6f 6d 00 would be converted to &quot;www.example.com&quot;. getdns_convert_fqdn_to_dns_name() does the reverse: it converts a null-terminated string in FQDN format to bytes in DNS format.</p>

<p><i>dns_name_wire_fmt</i> The non-compressed DNS wire format name (per RFC 1035) in a bindata structure that will be converted to/from an fqdn. In getdns_convert_fqdn_to_dns_name storage is allocated using the system allocator (malloc) and must be freed by the caller.</p>

<p><i>fqdn_as_string</i> a null terminated string to be converted to/from non-compressed DNS wire format name (per RFC 1035). In getdns_convert_dns_name_to_fqdn storage is allocated using the system allocator (malloc) and must be freed by the caller.</p>
 <h2>RETURN VALUES</h2>
<p>Upon successful completion the function returns <b>GETDNS_RETURN_GOOD</b></p>
 <h2>EXAMPLES</h2>
<p>TBD</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-libgetdns/">libgetdns</a></b>(3)</p>
