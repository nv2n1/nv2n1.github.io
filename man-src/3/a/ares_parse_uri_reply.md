---
title: "ares_parse_uri_reply(3)"
name: "ares_parse_uri_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_uri_reply/"
description: "ares_parse_uri_reply – Parse a reply to a DNS query of type URI"
---

<p>ares_parse_uri_reply – Parse a reply to a DNS query of type URI</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_uri_reply(const unsigned char* abuf, int alen,
                         struct ares_uri_reply** uri_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>ares_parse_uri_reply(3)</i> function parses the response to a query of type URI into a linked list of <i>struct ares_uri_reply</i> The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>uri_out</i>. It is the caller's responsibility to free the resulting <i>uri_out</i> structure when it is no longer needed using the function <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b>.</p>
<p>The structure <i>ares_uri_reply</i> contains the following fields:</p>
<pre>struct ares_uri_reply {
    struct ares_uri_reply       *next;
    unsigned short              weight;
    unsigned short              priority;
    char                        *uri;
    int                         ttl;
};</pre> <h2>RETURN VALUES</h2>
<p><b>ares_parse_uri_reply</b> can return any of the following values:</p>
<dl> 
<dt><b>ARES_SUCCESS</b></dt> 
<dd>The response was successfully parsed.</dd> 
<dt><b>ARES_EBADRESP</b></dt> 
<dd>The response was malformatted.</dd> 
<dt><b>ARES_ENODATA</b></dt> 
<dd>The response did not contain an answer to the query.</dd> 
<dt><b>ARES_ENOMEM</b></dt> 
<dd>Memory was exhausted.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_query/">ares_query</a></b>(3) <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a></b>(3)</p>
