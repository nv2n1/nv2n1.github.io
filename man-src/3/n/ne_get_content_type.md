---
title: "ne_get_content_type(3)"
name: "ne_get_content_type"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_get_content_type/"
description: "ne_get_content_type – retrieve content type of response"
---

<p>ne_get_content_type – retrieve content type of response</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_basic.h&gt;
typedef struct {
    const char *type, *subtype;
    const char *charset;
    char *value;
} ne_content_type;
int ne_get_content_type(ne_request *req, ne_content_type *ctype);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_get_content_type</b> function retrieves and parses the Content-Type header from the response to request <i>req</i>. If successful, all fields of the <i>ctype</i> structure are set (and are never NULL). The <i>value</i> field must be freed by the caller using <b>free</b> after use.</p> <h2>RETURN VALUE</h2>
<p><b>ne_get_content_type</b> returns zero if the response had a valid Content-Type header, or non-zero on error. On error, the <i>ctype</i> structure is not altered.</p> <h2>HISTORY</h2>
<p>A default <i>charset</i> value was returned for text/xml content-types in neon 0.36.0 and earlier; later versions use no default (per <b>RFC 7303</b>[1]).</p> <h2>SEE ALSO</h2>
<p><b>ne_xml_dispatch_request</b>(3), <b><a href="/docs/linux/man/3-ne_request_dispatch/">ne_request_dispatch</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 7303</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc7303</p>
