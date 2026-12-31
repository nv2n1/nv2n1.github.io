---

title: "ares_parse_aaaa_reply(3)"
name: "ares_parse_aaaa_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_aaaa_reply/"
description: "ares_parse_aaaa_reply – Parse a reply to a DNS query of type AAAA"
---

<p>ares_parse_aaaa_reply – Parse a reply to a DNS query of type AAAA</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_aaaa_reply(const unsigned char *abuf, int alen,
                          struct hostent **host,         
                          struct ares_addr6ttl *addrttls, int *naddrttls);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_parse_aaaa_reply</b> function parses the response to a query of type AAAA into a <b>struct hostent</b> and/or an array of <b>struct ares_addr6ttl</b>. The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>host</i>, if host is nonnull. It is the caller's responsibility to free the resulting host structure using <b><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a></b>(3) when it is no longer needed.</p>
<p>If <i>addrttls</i> and <i>naddrttls</i> are both nonnull, then up to *naddrttls <b>struct ares_addr6ttl</b> records are stored in the array pointed to by addrttls, and then *naddrttls is set to the number of records so stored. Note that the memory for these records is supplied by the caller.</p> <h2>RETURN VALUES</h2>
<p><b>ares_parse_aaaa_reply</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The response was successfully parsed.</dd> 
<dt><b>ARES_EBADRESP</b></dt> 
<dd>The response was malformatted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The response did not contain an answer to the query.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_gethostbyname/">ares_gethostbyname</a></b>(3), <b><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a></b>(3)</p>
