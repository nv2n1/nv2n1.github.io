---

title: "ares_parse_txt_reply(3)"
name: "ares_parse_txt_reply"
section: "3"
letter: "a"
url: "/docs/linux/man/3-ares_parse_txt_reply/"
description: "ares_parse_txt_reply – Parse a reply to a DNS query of type TXT"
---

<p>ares_parse_txt_reply – Parse a reply to a DNS query of type TXT</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ares.h&gt;
int ares_parse_txt_reply(const unsigned char* abuf, int alen,
                         struct ares_txt_reply **txt_out);
int ares_parse_txt_reply_ext(const unsigned char* abuf, int alen,
                             struct ares_txt_ext **txt_out);</code></pre><h2>DESCRIPTION</h2>
<p>The <i><a href="/docs/linux/man/3-ares_parse_txt_reply/">ares_parse_txt_reply</a>(3)</i> and <i>ares_parse_txt_reply_ext(3)</i> functions parse the response to a query of type TXT into a linked list (one element per sub-string) of <i>struct ares_txt_reply</i> (<i>struct ares_txt_ext</i>) The parameters <i>abuf</i> and <i>alen</i> give the contents of the response. The result is stored in allocated memory and a pointer to it stored into the variable pointed to by <i>txt_out</i>. It is the caller's responsibility to free the resulting <i>txt_out</i> structure when it is no longer needed using the function <b><a href="/docs/linux/man/3-ares_free_data/">ares_free_data</a>(3)</b>.</p>
<p>The structure <i>ares_txt_reply</i> contains the following fields:</p>
<pre>struct ares_txt_reply {
  struct ares_txt_reply  *next;
  unsigned int  length;
  unsigned char *txt;
};</pre>
<p>The structure <i>ares_txt_ext</i> contains the following fields:</p>
<pre>struct ares_txt_ext {
  struct ares_txt_ext  *next;
  unsigned int  length;
  unsigned char *txt;
  unsigned char record_start;
};</pre><p>The <i>record_start</i> field in <i>struct ares_txt_ext</i> is 1 if this structure is a start of a TXT record, and 0 if the structure is a continuation of a previous record. The linked list of the <i>struct ares_txt_ext</i> will have at least one item with <i>record_start</i> equal to 1, and may have some items with <i>record_start</i> equal to 0 between them.</p><p>These sequences of <i>struct ares_txt_ext</i> (starting from the item with <i>record_start</i> equal to 1, and ending right before the record start item) may be treated as either components of a single TXT record or as a multi-parted TXT record, depending on particular use case.</p> <h2>RETURN VALUES</h2>
<p><b>ares_parse_txt_reply</b> (<b>ares_parse_txt_reply_ext</b>) can return any of the following values:</p>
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
