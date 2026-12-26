---
title: "xcb_get_input_focus_unchecked(3)"
name: "xcb_get_input_focus_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_input_focus_unchecked/"
description: "xcb_get_input_focus -"
---

<p>xcb_get_input_focus -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><p>xcb_get_input_focus_cookie_t xcb_get_input_focus(xcb_connection_t *conn,</p><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_input_focus_reply_t {
    uint8_t      response_type;
    uint8_t      revert_to;
    uint16_t     sequence;
    uint32_t     length;
    xcb_window_t focus;
} xcb_get_input_focus_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_input_focus_reply_t *xcb_get_input_focus_reply(xcb_connection_t *conn, xcb_get_input_focus_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_INPUT_FOCUS</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>revert_to</i></dt> 
<dd>One of the following values:</dd>
</dl> <dl> 
<dt><i>XCB_INPUT_FOCUS_NONE</i></dt> 
<dd>The focus reverts to <i>XCB_NONE</i>, so no window will have the input focus.</dd> 
<dt><i>XCB_INPUT_FOCUS_POINTER_ROOT</i></dt> 
<dd>The focus reverts to <i>XCB_POINTER_ROOT</i> respectively. When the focus reverts, FocusIn and FocusOut events are generated, but the last-focus-change time is not changed.</dd> 
<dt><i>XCB_INPUT_FOCUS_PARENT</i></dt> 
<dd>The focus reverts to the parent (or closest viewable ancestor) and the new revert_to value is <i>XCB_INPUT_FOCUS_NONE</i>.</dd> 
<dt><i>XCB_INPUT_FOCUS_FOLLOW_KEYBOARD</i></dt> 
<dd>NOT YET DOCUMENTED. Only relevant for the xinput extension.</dd>
</dl> <p>TODO: NOT YET DOCUMENTED.</p>
<dl> 
<dt><i>focus</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_input_focus_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_input_focus_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_input_focus_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
