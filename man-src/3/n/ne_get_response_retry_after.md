---
title: "ne_get_response_retry_after(3)"
name: "ne_get_response_retry_after"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_get_response_retry_after/"
description: "ne_get_status, ne_get_response_location, ne_get_response_retry_after – retrieve HTTP response properties"
---

<p>ne_get_status, ne_get_response_location, ne_get_response_retry_after – retrieve HTTP response properties</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
const ne_status *ne_get_status(const ne_request *request);
ne_uri *ne_get_response_location(ne_request *request);
time_t ne_get_response_retry_after(ne_request *request);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_get_status</b> function returns a pointer to the HTTP status object giving the result of a request. The object returned only becomes valid once the request has been <i>successfully</i> dispatched (the return value of <b>ne_request_dispatch</b> or <b>ne_begin_request</b> was zero).</p>
<p>If the response includes a Location header, the <b>ne_get_response_location</b> function parses and resolves the URI-reference relative to the request target. If a fragment (&quot;#fragment&quot;) is applicable to the request target, it can be passed as an argument to allow appropriate relative resolution.</p>
<p>The <b>ne_get_response_retry_after</b> function parses any Retry-After header included in the response. If the header value uses a relative time, it is interpreted relative to the time the function was invoked, rather than the time the response was received, so the function should be used directly after dispatching the request.</p> <h2>RETURN VALUE</h2>
<p><b>ne_get_status</b> returns a pointer to the HTTP status object giving the result of a request. This pointer is valid until the associated request object is destroyed.</p>
<p><b>ne_get_response_location</b> returns a malloc-allocated ne_uri object, or NULL if either the URI in the Location header could not be parsed or the Location header was not present.</p>
<p><b>ne_get_response_retry_after</b> returns a time_t value, or zero if either no Retry-After header was included or the header value could not be parsed.</p> <h2>EXAMPLES</h2>
<p>Display the response status code of applying the HEAD method to some resource.</p>
 <pre>ne_request *req = ne_request_create(sess, &quot;HEAD&quot;, &quot;/foo/bar&quot;);
if (ne_request_dispatch(req))
   /* handle errors... */
else
   printf(&quot;Response status code was %d\n&quot;, ne_get_status(req)-&gt;code);
ne_request_destroy(req);</pre> <h2>HISTORY</h2>
<p><b>ne_get_response_location</b> is available in neon 0.34.0 and later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_status/">ne_status</a></b>(3), <b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
