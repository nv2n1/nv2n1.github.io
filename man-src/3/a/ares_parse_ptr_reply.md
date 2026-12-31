---

title: "ares_parse_ptr_reply(3)"
name: "ares_parse_ptr_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_ptr_reply/"
description: "ares_parse_ptr_reply – Parse a reply to a DNS query of type PTR into a hostent"
---

<p>ares_parse_ptr_reply – Parse a reply to a DNS query of type PTR into a hostent</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_ptr_reply(const unsigned char *abuf, int alen,
                         const void *addr, int addrlen,
                         int family, struct hostent **host);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_parse_ptr_reply</b> function parses the response to a query of type PTR into a <b>struct hostent</b>. The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The parameters <i>addr</i>, <i>addrlen</i>, and <i>family</i> specify which address was queried for; they are not used to verify the response, merely used to fill in the address of the <b>struct hostent</b>. The resulting <b>struct hostent</b> is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>host</i>. It is the caller's responsibility to free the resulting host structure using <b><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a></b>(3) when it is no longer needed.</p> <h2>RETURN VALUES</h2>
<p><b>ares_parse_ptr_reply</b> can return any of the following values:</p>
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
<p><b><a href="/docs/linux/man/3-ares_gethostbyaddr/">ares_gethostbyaddr</a></b>(3), <b><a href="/docs/linux/man/3-ares_free_hostent/">ares_free_hostent</a></b>(3)</p>
