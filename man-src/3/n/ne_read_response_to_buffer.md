---
title: "ne_read_response_to_buffer(3)"
name: "ne_read_response_to_buffer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-ne_read_response_to_buffer/"
description: "ne_read_response_to_fd, ne_read_response_to_buffer – read a response body"
---

<p>ne_read_response_to_fd, ne_read_response_to_buffer – read a response body</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;ne_request.h&gt;
int ne_read_response_to_fd(ne_request *req, int fd);
int ne_read_response_to_buffer(ne_request *req, char *data, size_t *buflen);</code></pre><h2>DESCRIPTION</h2>
<p>To read an HTTP response body the functions <b>ne_read_response_to_fd</b> and <b>ne_read_response_to_buffer</b> can be used. These functions are wrappers for <b>ne_read_response_block</b> and must be called only after <b>ne_begin_request</b> has been called successfully for the request.</p>
<p>The <b>ne_read_response_to_fd</b> function writes the response body content to the file descriptor passed as the <i>fd</i> parameter.</p>
<p>The <b>ne_read_response_to_buffer</b> function writes the response body content to the buffer passed as the <i>buf</i> parameter, which has length passed via the *<i>buflen</i> parameter. On success, the *<i>buflen</i> is updated with the number of bytes written to the buffer.</p>
<p>After the response body has been read successfully, <b>ne_end_request</b> must be called. If a failure occurs while reading the response body, the connection must be closed using <b><a href="/docs/linux/man/3-ne_close_connection/">ne_close_connection</a></b>(3).</p> <h2>RETURN VALUE</h2>
<p>Both functions return zero on success, or an NE_* error code on failure. The <b>ne_read_response_to_buffer</b> function returns NE_FAILED if the response message length is larger than the buffer length.</p> <h2>HISTORY</h2>
<p><b>ne_read_response_to_buffer</b> is available in neon 0.36.0 and later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ne_request_create/">ne_request_create</a></b>(3), <b><a href="/docs/linux/man/3-ne_set_error/">ne_set_error</a></b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001-2026 Joe Orton</p>
