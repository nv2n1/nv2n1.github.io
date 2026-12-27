---
title: "xcb_open_font_checked(3)"
name: "xcb_open_font_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_open_font_checked/"
description: "xcb_open_font – opens a font"
---

<p>xcb_open_font – opens a font</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_open_font(xcb_connection_t *conn, xcb_font_t fid, uint16_t name_len, const char *name);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>fid</i></dt> 
<dd>The ID with which you will refer to the font, created by <i>xcb_generate_id</i>.</dd> 
<dt><i>name_len</i></dt> 
<dd>Length (in bytes) of <i>name</i>.</dd> 
<dt><i>name</i></dt> 
<dd>A pattern describing an X core font.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Opens any X core font matching the given <i>name</i> (for example &quot;-misc-fixed-*&quot;).</p>
<p>Note that X core fonts are deprecated (but still supported) in favor of client-side rendering using Xft.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_open_font_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_name_error_t</i></dt> 
<dd>No font matches the given <i>name</i>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3), <b>xcb_generate_id</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
