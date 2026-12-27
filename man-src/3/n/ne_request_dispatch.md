---
title: "ne_request_dispatch(3)"
name: "ne_request_dispatch"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_request_dispatch/"
description: "ne_request_create, ne_request_dispatch, ne_request_destroy – low-level HTTP request handling"
---

<p>ne_request_create, ne_request_dispatch, ne_request_destroy – low-level HTTP request handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
ne_request *ne_request_create(ne_session *session, const char *method, const char *target);
int ne_request_dispatch(ne_request *req);
void ne_request_destroy(ne_request *req);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_request</b> object represents an HTTP request and the associated response. The <b>ne_request_create</b> function creates a new request object for the given <i>session</i>. The target resource for the request is identified by the <i>target</i>, parameter, and the method to be performed on that resource via the <i>method</i> parameter.</p>
<p>The <i>target</i> string used must conform to the request-target definition given in <b>RFC 9112</b>[1]. Usually this will take the abolute-path form, which optionally includes a query string.</p>
<p>To <i>dispatch</i> a request, and process the response, the <b>ne_request_dispatch</b> function can be used. An alternative is to use the (more complex, but more flexible) combination of the <b>ne_begin_request</b>, <b>ne_end_request</b>, and <b>ne_read_response_block</b> functions; see <b>ne_begin_request</b>. <i>Dispatching</i> a request may require multiple iterations of a request being sent and response received, for example if authentication is used (see <b><a href="/docs/linux/man/3-ne_set_server_auth/">ne_set_server_auth</a></b>(3)), or if a persistent connection times out; this is handled internally by <b>ne_request_dispatch</b>.</p>
<p>To add extra headers in the request, the functions <b><a href="/docs/linux/man/3-ne_add_request_header/">ne_add_request_header</a></b>(3) and <b><a href="/docs/linux/man/3-ne_print_request_header/">ne_print_request_header</a></b>(3) can be used. To include a message body with the request, one of the functions <b>ne_set_request_body_buffer</b>, <b>ne_set_request_body_fd</b>, or <b>ne_set_request_body_provider</b> can be used.</p>
<p>The return value of <b>ne_request_dispatch</b> indicates merely whether the request was sent and the response read successfully. To discover the result of the operation, <b><a href="/docs/linux/man/3-ne_get_status/">ne_get_status</a></b>(3), along with any processing of the response headers and message body.</p>
<p>A request can only be dispatched once: calling <b>ne_request_dispatch</b> more than once on a single <b>ne_request</b> object produces undefined behaviour. Once all processing associated with the request object is complete, use the <b>ne_request_destroy</b> function to destroy the resources associated with it. Any subsequent use of the request object produces undefined behaviour.</p>
<p>Request methods are assumed to be <b>idempotent</b>[2] by default. For a request using a non-idempotent method such as POST, the NE_REQFLAG_IDEMPOTENT flag must be disabled using <b><a href="/docs/linux/man/3-ne_set_request_flag/">ne_set_request_flag</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>ne_request_create</b> function returns a pointer to a request object (and never NULL).</p>
<p>The <b>ne_request_dispatch</b> function returns zero if the request was dispatched successfully, and a non-zero error code code otherwise, as described in the following section.</p> <h2>ERROR CODES</h2>
<p>Error codes have a non-zero value, and correspond to an NE_* macro definition, as listed below. Future versions of neon may introduce additional error code definitions. Functions which return an error code and have an associated session object set the session error string (see <b><a href="/docs/linux/man/3-ne_get_error/">ne_get_error</a></b>(3)) unless documented otherwise.</p>
<p><b>NE_ERROR</b></p>
<p>Request failed (see session error string)</p>
<p><b>NE_LOOKUP</b></p>
<p>The DNS lookup for the server (or proxy server) failed.</p>
<p><b>NE_AUTH</b></p>
<p>Authentication failed on the server.</p>
<p><b>NE_PROXYAUTH</b></p>
<p>Authentication failed on the proxy server.</p>
<p><b>NE_CONNECT</b></p>
<p>A connection to the server could not be established.</p>
<p><b>NE_TIMEOUT</b></p>
<p>A timeout occurred while waiting for the server to respond.</p>
<p><b>NE_REDIRECT</b></p>
<p>A valid redirect was retuerned. <i>Note:</i> Only returned if redirect handling is registered for the session using <b>ne_redirect_register</b>(3).</p> <h2>NOTES</h2>
<p>The <i>path</i>, <i>method</i> and <i>target</i> parameters of <b>ne_request_create</b> are used directly in request data without validation, so must not be taken from untrusted sources. For example, allowing insertion of unescaped CR, LF or other control characters in these parameters may result in unexpected or insecure behaviour.</p>
<p>neon does not impose any length restrictions on request input data.</p> <h2>EXAMPLE</h2>
<p>An example of applying a MKCOL operation to the resource at the location http://www.example.com/foo/bar/:</p>
 <pre>ne_session *sess = ne_session_create(&quot;http&quot;, &quot;www.example.com&quot;, 80);
ne_request *req = ne_request_create(sess, &quot;MKCOL&quot;, &quot;/foo/bar/&quot;);
if (ne_request_dispatch(req)) {
   printf(&quot;Request failed: %s\n&quot;, ne_get_error(sess));
}
ne_request_destroy(req);</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_session_create/">ne_session_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_get_error/">ne_get_error</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_error/">ne_set_error</a></b>(3), <b><a href="/docs/linux/man/3-ne_get_status/">ne_get_status</a></b>(3), <b><a href="/docs/linux/man/3-ne_add_request_header/">ne_add_request_header</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_request_body_buffer/">ne_set_request_body_buffer</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_request_flag/">ne_set_request_flag</a></b>(3), <b>ne_redirect_register</b>(3).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p> <h2>REFERENCES</h2>
<dl> 
<dt> 1.</dt> 
<dd>RFC 9112</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc9112</p>
<dl> 
<dt> 2.</dt> 
<dd>idempotent</dd>
</dl>
<p>https://www.rfc-editor.org/rfc/rfc9110.html#name-idempotent-methods</p>
