---

title: "ares_create_query(3)"
name: "ares_create_query"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_create_query/"
description: "ares_create_query – Compose a single-question DNS query buffer"
---

<p>ares_create_query – Compose a single-question DNS query buffer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_create_query(const char *name,
                      int dnsclass,
                      int type,
                      unsigned short id,
                      int rd,
                      unsigned char **buf,
                      int *buflen,
                      int max_udp_size)</code></pre><h2>DESCRIPTION</h2>
<p>This function is deprecated as of c-ares 1.22, please use <i>ares_dns_record_create(3)</i> instead.</p>
<p>The <i><a href="/docs/linux/man/3-ares_create_query/">ares_create_query</a>(3)</i> function composes a DNS query with a single question. The parameter <i>name</i> gives the query name as a NUL-terminated C string of period-separated labels optionally ending with a period; periods and backslashes within a label must be escaped with a backlash.</p>
<p>The parameters <i>dnsclass</i> and <i>type</i> give the class and type of the query using the values defined in <b>&lt;arpa/nameser.h&gt;</b>.</p>
<p>The parameter <i>id</i> gives a 16-bit identifier for the query.</p>
<p>The parameter <i>rd</i> should be nonzero if recursion is desired, zero if not.</p>
<p>The query will be placed in an allocated buffer, a pointer to which will be stored in the variable pointed to by <i>buf</i>, and the length of which will be stored in the variable pointed to by <i>buflen</i>.</p>
<p>It is the caller's responsibility to free this buffer using <i><a href="/docs/linux/man/3-ares_free_string/">ares_free_string</a>(3)</i> when it is no longer needed. The parameter <i>max_udp_size</i> should be nonzero to activate EDNS. Usage of <i><a href="/docs/linux/man/3-ares_create_query/">ares_create_query</a>(3)</i> with <i>max_udp_size</i> set to zero is equivalent to using <i><a href="/docs/linux/man/3-ares_mkquery/">ares_mkquery</a>(3)</i>.</p> <h2>RETURN VALUES</h2>
<p><b>ares_create_query</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>Construction of the DNS query succeeded.</dd> 
<dt><b>ARES_ENOTFOUND</b></dt> 
<dd>The query name <i>name</i> refers to a <i>.onion</i> domain name. See RFC 7686.</dd> 
<dt><b>ARES_EBADNAME</b></dt> 
<dd>The query name <i>name</i> could not be encoded as a domain name, either because it contained a zero-length label or because it contained a label of more than 63 characters.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>Added in c-ares 1.10.0</p> <h2>SEE ALSO</h2>
<p><b>ares_dns_record</b>(3), <b><a href="/docs/linux/man/3-ares_expand_name/">ares_expand_name</a></b>(3), <b><a href="/docs/linux/man/3-ares_free_string/">ares_free_string</a></b>(3), <b><a href="/docs/linux/man/3-ares_mkquery/">ares_mkquery</a></b>(3)</p>
