---
title: "xcb_get_screen_saver_unchecked(3)"
name: "xcb_get_screen_saver_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_screen_saver_unchecked/"
description: "xcb_get_screen_saver -"
---

<p>xcb_get_screen_saver -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><p>xcb_get_screen_saver_cookie_t xcb_get_screen_saver(xcb_connection_t *conn,</p><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_screen_saver_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t timeout;
    uint16_t interval;
    uint8_t  prefer_blanking;
    uint8_t  allow_exposures;
    uint8_t  pad1[18];
} xcb_get_screen_saver_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_screen_saver_reply_t *xcb_get_screen_saver_reply(xcb_connection_t *conn, xcb_get_screen_saver_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_SCREEN_SAVER</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>timeout</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>interval</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>prefer_blanking</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_BLANKING_NOT_PREFERRED</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_BLANKING_PREFERRED</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_BLANKING_DEFAULT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>
<dl> 
<dt><i>allow_exposures</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_EXPOSURES_NOT_ALLOWED</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_EXPOSURES_ALLOWED</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_EXPOSURES_DEFAULT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_screen_saver_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_screen_saver_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_screen_saver_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
