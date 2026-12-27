---
title: "xcb_x_print_print_get_document_data_data_length(3)"
name: "xcb_x_print_print_get_document_data_data_length"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_x_print_print_get_document_data_data_length/"
description: "xcb_x_print_print_get_document_data -"
---

<p>xcb_x_print_print_get_document_data -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xprint.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_x_print_print_get_document_data_cookie_t xcb_x_print_print_get_document_data(xcb_connection_t *conn, xcb_x_print_pcontext_t context, uint32_t max_bytes);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_x_print_print_get_document_data_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t status_code;
    uint32_t finished_flag;
    uint32_t dataLen;
    uint8_t  pad1[12];
} xcb_x_print_print_get_document_data_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_x_print_print_get_document_data_reply_t *xcb_x_print_print_get_document_data_reply(xcb_connection_t *conn, xcb_x_print_print_get_document_data_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>uint8_t *xcb_x_print_print_get_document_data_data(const xcb_x_print_print_get_document_data_request_t *reply);
int xcb_x_print_print_get_document_data_data_length(const xcb_x_print_print_get_document_data_reply_t *reply);
xcb_generic_iterator_t xcb_x_print_print_get_document_data_data_end(const xcb_x_print_print_get_document_data_reply_t *reply);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>context</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>max_bytes</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_X_PRINT_PRINT_GET_DOCUMENT_DATA</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>status_code</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>finished_flag</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>dataLen</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_x_print_print_get_document_data_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_x_print_print_get_document_data_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_x_print_print_get_document_data_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xprint.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
