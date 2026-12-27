---
title: "ne_set_request_body_provider(3)"
name: "ne_set_request_body_provider"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_set_request_body_provider/"
description: "ne_set_request_body_buffer, ne_set_request_body_fd, ne_set_request_body_provider – include a message body with a request"
---

<p>ne_set_request_body_buffer, ne_set_request_body_fd, ne_set_request_body_provider – include a message body with a request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
void ne_set_request_body_buffer(ne_request *req, const char *buf, size_t count);
int ne_set_request_body_fd(ne_request *req, int fd, ne_off_t begin, ne_off_t length);
typedef ssize_t (*ne_provide_body)(void *userdata, char *data, size_t buflen);
int ne_set_request_body_provider(ne_request *req, ne_off_t length, ne_provide_body provider, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ne_set_request_body_buffer</b> function specifies that a message body should be included with the body, which is stored in the <i>count</i> bytes buffer <i>buf</i>.</p>
<p>The <b>ne_set_request_body_fd</b> function can be used to include a message body with a request which is read from a file descriptor. The body is read from the file descriptor <i>fd</i>, which must be a associated with a seekable file (not a pipe, socket, or FIFO). <i>count</i> bytes are read, beginning at offset <i>begin</i> (hence, passing <i>begin</i> as zero means the body is read from the beginning of the file).</p>
<p>For both above functions, the source of the request body must survive until the request has been dispatched; neither the memory buffer passed to <b>ne_set_request_body_buffer</b> nor the file descriptor passed to <b>ne_set_request_body_fd</b> are copied internally.</p>
<p>The <b>ne_set_request_body_provider</b> function can be used to include a message body with a request which is provided by a callback function. The body length passed in the <i>length</i> paramater must be positive, or if a chunked request body is required, as covered below, -1 can be used.</p>
<p>Before sending the body, the callback is invoked once with the <i>buflen</i> parameter as 0. The body is then read by invoking the callback repeatedly until it returns 0 indicating the end-of-body. The callback return value must be as follows:</p>
<p>less than 0</p>
<p>An error; the request will be aborted. The session error string must be set via <b>ne_set_error</b>.</p>
<p>0</p>
<p>End of body.</p>
<p>between 0 and <b>buflen</b></p>
<p>Number of bytes of request body data.</p> <h3>Chunked request bodies</h3>
<p>Chunked request bodies are only sent when <b>ne_set_request_body_provider</b> is used and -1 is passed as the <i>length</i>. In this case, the length of the request body does not have to be determined ahead of time. The end of the request body is indicated by returning 0 from the callback function.</p>
<p>Before using a chunked request body, the caller must determine that HTTP/1.1 is supported (by the origin server and any HTTP proxy server configured). This can be done by testing that <b>ne_version_pre_http11</b> returns zero after performing an OPTIONS or HEAD request.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_error/">ne_set_error</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
