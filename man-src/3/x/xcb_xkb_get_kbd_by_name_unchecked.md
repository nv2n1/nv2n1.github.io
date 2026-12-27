---
title: "xcb_xkb_get_kbd_by_name_unchecked(3)"
name: "xcb_xkb_get_kbd_by_name_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_get_kbd_by_name_unchecked/"
description: "xcb_xkb_get_kbd_by_name -"
---

<p>xcb_xkb_get_kbd_by_name -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_xkb_get_kbd_by_name_cookie_t xcb_xkb_get_kbd_by_name(xcb_connection_t *conn, xcb_xkb_device_spec_t deviceSpec, uint16_t need, uint16_t want, uint8_t load);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_xkb_get_kbd_by_name_reply_t {
    uint8_t       response_type;
    uint8_t       deviceID;
    uint16_t      sequence;
    uint32_t      length;
    xcb_keycode_t minKeyCode;
    xcb_keycode_t maxKeyCode;
    uint8_t       loaded;
    uint8_t       newKeyboard;
    uint16_t      found;
    uint16_t      reported;
    uint8_t       pad0[16];
} xcb_xkb_get_kbd_by_name_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_xkb_get_kbd_by_name_reply_t *xcb_xkb_get_kbd_by_name_reply(xcb_connection_t *conn, xcb_xkb_get_kbd_by_name_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h3>Reply accessors</h3><pre><code>xcb_xkb_get_kbd_by_name_replies_t *xcb_xkb_get_kbd_by_name_replies (const xcb_xkb_get_kbd_by_name_request_t *reply)</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>deviceSpec</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>need</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>want</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>load</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_XKB_GET_KBD_BY_NAME</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>deviceID</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>minKeyCode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>maxKeyCode</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>loaded</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>newKeyboard</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>found</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>reported</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_xkb_get_kbd_by_name_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_xkb_get_kbd_by_name_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_xkb_get_kbd_by_name_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
