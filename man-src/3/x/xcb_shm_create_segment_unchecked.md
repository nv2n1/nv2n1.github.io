---
title: "xcb_shm_create_segment_unchecked(3)"
name: "xcb_shm_create_segment_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shm_create_segment_unchecked/"
description: "xcb_shm_create_segment – Asks the server to allocate a shared memory segment."
---

<p>xcb_shm_create_segment – Asks the server to allocate a shared memory segment.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shm.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_shm_create_segment_cookie_t xcb_shm_create_segment(xcb_connection_t *conn, xcb_shm_seg_t shmseg, uint32_t size, uint8_t read_only);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_shm_create_segment_reply_t {
    uint8_t  response_type;
    uint8_t  nfd;
    uint16_t sequence;
    uint32_t length;
    uint8_t  pad0[24];
} xcb_shm_create_segment_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_shm_create_segment_reply_t *xcb_shm_create_segment_reply(xcb_connection_t *conn, xcb_shm_create_segment_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>shmseg</i></dt> 
<dd>A shared memory segment ID created with xcb_generate_id().</dd> 
<dt><i>size</i></dt> 
<dd>The size of the segment to create.</dd> 
<dt><i>read_only</i></dt> 
<dd>True if the server should map the segment read-only; otherwise false.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_SHM_CREATE_SEGMENT</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>nfd</i></dt> 
<dd>The number of file descriptors sent by the server. Will always be 1.</dd> 
<dt><i>shm_fd</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Asks the server to allocate a shared memory segment. The server’s reply will include a file descriptor for the client to pass to mmap().</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_shm_create_segment_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_shm_create_segment_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_shm_create_segment_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from shm.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
