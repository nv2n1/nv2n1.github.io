---

title: "ares_parse_naptr_reply(3)"
name: "ares_parse_naptr_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_naptr_reply/"
description: "ares_parse_naptr_reply – Parse a reply to a DNS query of type NAPTR"
---

<p>ares_parse_naptr_reply – Parse a reply to a DNS query of type NAPTR</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_naptr_reply(const unsigned char* abuf, int alen,
                           struct ares_naptr_reply** naptr_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ares_parse_naptr_reply</b> function parses the response to a query of type NAPTR into a linked list of <i>struct ares_naptr_reply</i> The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>naptr_out</i>. It is the caller's responsibility to free the resulting <i>naptr_out</i> structure when it is no longer needed using the function <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b>.</p>
<p>The structure <i>ares_naptr_reply</i> contains the following fields:</p>

<pre>struct ares_naptr_reply {
    struct ares_naptr_reply *next;
    unsigned char *flags;
    unsigned char *service;
    unsigned char *regexp;
    char *replacement;
    unsigned short order;
    unsigned short preference;
};</pre><h2>RETURN VALUES</h2>
<p><b>ares_parse_naptr_reply</b> can return any of the following values:</p>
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
<p>This function was first introduced in c-ares version 1.7.6.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ares_query/">ares_query</a></b>(3) <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a></b>(3)</p>
