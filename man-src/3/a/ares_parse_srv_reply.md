---

title: "ares_parse_srv_reply(3)"
name: "ares_parse_srv_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_srv_reply/"
description: "ares_parse_srv_reply – Parse a reply to a DNS query of type SRV"
---

<p>ares_parse_srv_reply – Parse a reply to a DNS query of type SRV</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_srv_reply(const unsigned char* abuf, int alen,
                         struct ares_srv_reply** srv_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_parse_srv_reply</b> function parses the response to a query of type SRV into a linked list of <i>struct ares_srv_reply</i> The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>srv_out</i>. It is the caller's responsibility to free the resulting <i>srv_out</i> structure when it is no longer needed using the function <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b>.</p>
<p>The structure <i>ares_srv_reply</i> contains the following fields:</p>

<pre>struct ares_srv_reply {
    struct ares_srv_reply  *next;
    unsigned short weight;
    unsigned short priority;
    unsigned short port;
    char *host;
};</pre><h2>RETURN VALUES</h2>
<p><b>ares_parse_srv_reply</b> can return any of the following values:</p>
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
<p>This function was first introduced in c-ares version 1.7.0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_query/">ares_query</a></b>(3) <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a></b>(3)</p>
