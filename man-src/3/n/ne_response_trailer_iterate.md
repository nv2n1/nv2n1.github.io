---
title: "ne_response_trailer_iterate(3)"
name: "ne_response_trailer_iterate"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_response_trailer_iterate/"
description: "ne_get_response_header, ne_get_response_trailer, ne_response_header_iterate, ne_response_trailer_iterate – functions to access response headers and trailers"
---

<p>ne_get_response_header, ne_get_response_trailer, ne_response_header_iterate, ne_response_trailer_iterate – functions to access response headers and trailers</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
const char *ne_get_response_header(ne_request *request, const char *name);
const char *ne_get_response_trailer(ne_request *req, const char *name);
void *ne_response_header_iterate(ne_request *request, void *cursor, const char **name, const char **value);
void *ne_response_trailer_iterate(ne_request *request, void *cursor, const char **name, const char **value);</code></pre><h2>DESCRIPTION</h2>
<p>To retrieve the value of a response header field, the <b>ne_get_response_header</b> function can be used, and is given the name of the header to return. If multiple HTTP response headers are received with the same name, their values are combined together in a comma-separated list.</p>
<p>To retrieve the value of a header from a chunked response trailer section (sent after, rather than before, the response body), <b>ne_get_response_trailer</b> can be used. This function otherwise has the same semantics as <b>ne_get_response_header</b>. Note that trailer fields are used rarely and should be interpreted with care, see <b>RFC 9110 §6.5</b>[1].</p>
<p>To iterate over all the response headers returned, the <b>ne_response_header_iterate</b> function can be used. This function takes a <i>cursor</i> parameter which should be NULL to retrieve the first header. The function stores the name and value of the next header header in the <i>name</i> and <i>value</i> parameters, and returns a new cursor pointer which can be passed to <b>ne_response_header_iterate</b> to retrieve the next header.</p>
<p>The <b>ne_response_trailer_iterate</b> function has the same semantics as <b>ne_response_header_iterate</b> except it operates on the response trailer fields rather than the header section.</p> <h2>RETURN VALUE</h2>
<p><b>ne_get_response_header</b> and <b>ne_get_response_trailer</b> each return a string, or NULL if no header or trailer field with that name was found. The return value pointer is valid only until the next call to <b>ne_begin_request</b> or <b>ne_request_destroy</b> for the same request.</p>
<p>Likewise, the cursor, names, and values returned by <b>ne_response_header_iterate</b> or <b>ne_response_trailer_iterate</b> are only valid until the next call to <b>ne_begin_request</b> or until the request object is destroyed.</p> <h2>EXAMPLES</h2>
<p>The following code will output the value of the Last-Modified header for a resource:</p>
 <pre>ne_request *req = ne_request_create(sess, &quot;GET&quot;, &quot;/foo.txt&quot;);
if (ne_request_dispatch(req) == NE_OK) {
    const char *mtime = ne_get_response_header(req, &quot;Last-Modified&quot;);
    if (mtime) {
        printf(&quot;/foo.txt has last-modified value %s\n&quot;, mtime);
    }
}
ne_request_destroy(req);</pre> <h2>HISTORY</h2>
<p><b>ne_get_response_trailer</b> and <b>ne_response_trailer_iterate</b> are available in neon 0.37.0 and later. In older releases, trailer fields were merged with normal response headers and could be accessed using <b>ne_get_response_header</b> or <b>ne_response_header_iterate</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_request_destroy/">ne_request_destroy</a></b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 9110 §6.5</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc9110.html#name-trailer-fields</p>
