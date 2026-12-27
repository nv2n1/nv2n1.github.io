---
title: "xcb_ungrab_key_checked(3)"
name: "xcb_ungrab_key_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_ungrab_key_checked/"
description: "xcb_ungrab_key – release a key combination"
---

<p>xcb_ungrab_key – release a key combination</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_ungrab_key(xcb_connection_t *conn, xcb_keycode_t key, xcb_window_t grab_window, uint16_t modifiers);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>key</i></dt> 
<dd>The keycode of the specified key combination. <p>Using the special value <i>XCB_GRAB_ANY</i> means releasing all possible key codes.</p> </dd> 
<dt><i>grab_window</i></dt> 
<dd>The window on which the grabbed key combination will be released.</dd> 
<dt><i>modifiers</i></dt> 
<dd>The modifiers of the specified key combination. <p>Using the special value <i>XCB_MOD_MASK_ANY</i> means releasing the key combination with every possible modifier combination.</p> </dd>
</dl> <h2>DESCRIPTION</h2>
<p>Releases the key combination on <i>grab_window</i> if you grabbed it using <i>xcb_grab_key</i> before.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_ungrab_key_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_value_error_t</i></dt> 
<dd>TODO: reasons?</dd> 
<dt><i>xcb_window_error_t</i></dt> 
<dd>The specified <i>grab_window</i> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b><a href="/docs/linux/man/3-xcb_grab_key/">xcb_grab_key</a></b>(3), <b><a href="/docs/linux/man/1-xev/">xev</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
