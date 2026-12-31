---

title: "ares_parse_soa_reply(3)"
name: "ares_parse_soa_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_soa_reply/"
description: "ares_parse_soa_reply – Parse a reply to a DNS query of type SOA"
---

<p>ares_parse_soa_reply – Parse a reply to a DNS query of type SOA</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_soa_reply(const unsigned char* abuf, int alen,
                         struct ares_soa_reply** soa_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_parse_soa_reply</b> function parses the response to a query of type SOA into a <i>struct ares_soa_reply</i>. The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>soa_out</i>. It is the caller's responsibility to free the resulting <i>soa_out</i> structure when it is no longer needed using the function <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b>.</p>
<p>The structure <i>ares_soa_reply</i> contains the following fields:</p>

<pre>struct ares_soa_reply {
	char *nsname;
	char *hostmaster;
	unsigned int serial;
	unsigned int refresh;
	unsigned int retry;
	unsigned int expire;
	unsigned int minttl;
};</pre><h2>RETURN VALUES</h2>
<p><b>ares_parse_soa_reply</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The response was successfully parsed.</dd> 
<dt><b>ARES_EBADRESP</b></dt> 
<dd>The response was malformatted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The response did not contain an answer to the query.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd>
</dl> <h2>AVAILABILITY</h2>
<p>This function was first introduced in c-ares version 1.9.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_query/">ares_query</a></b>(3) <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a></b>(3)</p>
