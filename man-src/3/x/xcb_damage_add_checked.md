---
title: "xcb_damage_add_checked(3)"
name: "xcb_damage_add_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_damage_add_checked/"
description: "xcb_damage_add – Add a region to a previously created Damage object."
---

<p>xcb_damage_add – Add a region to a previously created Damage object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/damage.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_damage_add(xcb_connection_t *conn, xcb_drawable_t drawable, xcb_xfixes_region_t region);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>region</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This updates the regions of damage recorded in a a Damage object. See https://www.x.org/releases/current/doc/damageproto/damageproto.txt for details.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_damage_add_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from damage.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
