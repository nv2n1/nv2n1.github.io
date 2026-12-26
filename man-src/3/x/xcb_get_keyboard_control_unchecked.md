---
title: "xcb_get_keyboard_control_unchecked(3)"
name: "xcb_get_keyboard_control_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_keyboard_control_unchecked/"
description: "xcb_get_keyboard_control -"
---

<p>xcb_get_keyboard_control -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><p>xcb_get_keyboard_control_cookie_t xcb_get_keyboard_control(xcb_connection_t *conn,</p><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_keyboard_control_reply_t {
    uint8_t  response_type;
    uint8_t  global_auto_repeat;
    uint16_t sequence;
    uint32_t length;
    uint32_t led_mask;
    uint8_t  key_click_percent;
    uint8_t  bell_percent;
    uint16_t bell_pitch;
    uint16_t bell_duration;
    uint8_t  pad0[2];
    uint8_t  auto_repeats[32];
} xcb_get_keyboard_control_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_keyboard_control_reply_t *xcb_get_keyboard_control_reply(xcb_connection_t *conn, xcb_get_keyboard_control_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_KEYBOARD_CONTROL</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>global_auto_repeat</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_AUTO_REPEAT_MODE_OFF</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_AUTO_REPEAT_MODE_ON</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>XCB_AUTO_REPEAT_MODE_DEFAULT</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>
<dl> 
<dt><i>led_mask</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>key_click_percent</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bell_percent</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bell_pitch</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>bell_duration</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>auto_repeats</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_keyboard_control_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_keyboard_control_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_keyboard_control_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
