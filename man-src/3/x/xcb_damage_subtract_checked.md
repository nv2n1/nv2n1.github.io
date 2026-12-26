---
title: "xcb_damage_subtract_checked(3)"
name: "xcb_damage_subtract_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_damage_subtract_checked/"
description: "xcb_damage_subtract – Remove regions from a previously created Damage object."
---

<p>xcb_damage_subtract – Remove regions from a previously created Damage object.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/damage.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_damage_subtract(xcb_connection_t *conn, xcb_damage_damage_t damage, xcb_xfixes_region_t repair, xcb_xfixes_region_t parts);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>damage</i></dt> 
<dd>The ID you provided to <i>xcb_create_damage</i>.</dd> 
<dt><i>repair</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>parts</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This updates the regions of damage recorded in a a Damage object. See https://www.x.org/releases/current/doc/damageproto/damageproto.txt for details.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_damage_subtract_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from damage.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
