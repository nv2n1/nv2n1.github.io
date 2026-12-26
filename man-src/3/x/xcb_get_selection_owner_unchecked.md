---
title: "xcb_get_selection_owner_unchecked(3)"
name: "xcb_get_selection_owner_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_get_selection_owner_unchecked/"
description: "xcb_get_selection_owner – Gets the owner of a selection"
---

<p>xcb_get_selection_owner – Gets the owner of a selection</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_get_selection_owner_cookie_t xcb_get_selection_owner(xcb_connection_t *conn, xcb_atom_t selection);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_get_selection_owner_reply_t {
    uint8_t      response_type;
    uint8_t      pad0;
    uint16_t     sequence;
    uint32_t     length;
    xcb_window_t owner;
} xcb_get_selection_owner_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_get_selection_owner_reply_t *xcb_get_selection_owner_reply(xcb_connection_t *conn, xcb_get_selection_owner_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>selection</i></dt> 
<dd>The selection.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_GET_SELECTION_OWNER</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>owner</i></dt> 
<dd>The current selection owner window.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Gets the owner of the specified selection.</p>
<p>TODO: briefly explain what a selection is.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_get_selection_owner_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_get_selection_owner_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_get_selection_owner_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_atom_error_t</i></dt> 
<dd><i>selection</i> does not refer to a valid atom.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb_set_selection_owner/">xcb_set_selection_owner</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
