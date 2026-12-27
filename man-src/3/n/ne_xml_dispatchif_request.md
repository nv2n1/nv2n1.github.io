---
title: "ne_xml_dispatchif_request(3)"
name: "ne_xml_dispatchif_request"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_xml_dispatchif_request/"
description: "ne_xml_parse_response, ne_xml_dispatch_request, ne_xml_dispatchif_request – helper functions for parsing XML responses"
---

<p>ne_xml_parse_response, ne_xml_dispatch_request, ne_xml_dispatchif_request – helper functions for parsing XML responses</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_xmlreq.h&gt;
int ne_xml_parse_response(ne_request *req, ne_xml_parser *parser);
int ne_xml_dispatch_request(ne_request *req, ne_xml_parser *parser);
int ne_xml_dispatchif_request(ne_request *req, ne_xml_parser *parser, ne_accept_response acceptor, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_xml_parse_response</b> function reads an HTTP response body and processes it using the given XML parser. The function must be called <b>ne_begin_request</b> has returned successfully for the request, and then invokes <b>ne_read_response_block</b> until the entire response body has been read. On successful return, <b>ne_end_request</b> must be called to finalise response processing.</p>
<p>The <b>ne_xml_dispatch_request</b> and <b>ne_xml_dispatchif_request</b> functions is equivalent to calling <b><a href="/docs/linux/man/3-ne_request_dispatch/">ne_request_dispatch</a></b>(3) to dispatch an HTTP request and process the response, parsing the response body using the given XML parser under certain conditions:</p>

<p>•For <b>ne_xml_dispatch_request</b>, any 2xx class response with an XML content-type.</p>

<p>•For <b>ne_xml_dispatchif_request</b>, if the <i>acceptor</i> callback returns non-zero, and the response uses an XML content-type.</p>
<p>In both cases, the rules in <b>RFC 7303</b>[1] are followed to identify XML content-types, that is text/xml, application/xml, or any other content-type ending in a +xml suffix. The <i>userdata</i> parameter is passed to the <i>acceptor</i> function.</p>
<p>For all three functions:</p>

<p>•the XML parser is invoked repeatedly until the end of the document is reached.</p>

<p>•if an error occurs during XML parsing, the session error string is set to describe the parse error, and the connection is terminated without continuing to process the response..</p>
 <h2>RETURN VALUE</h2>
<p>All functions documented here return zero on success, or an NE_* error code on failure.</p> <h2>HISTORY</h2>
<p><b>ne_xml_dispatchif_request</b> is available in neon 0.36.0 and later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_xml_create/">ne_xml_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_request_dispatch/">ne_request_dispatch</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 7303</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc7303</p>
