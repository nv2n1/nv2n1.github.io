---
title: "xcb_damage_create_checked(3)"
name: "xcb_damage_create_checked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_damage_create_checked/"
description: "xcb_damage_create – Creates a Damage object to monitor changes to a drawable."
---

<p>xcb_damage_create – Creates a Damage object to monitor changes to a drawable.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/damage.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_void_cookie_t xcb_damage_create(xcb_connection_t *conn, xcb_damage_damage_t damage, xcb_drawable_t drawable, uint8_t level);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>damage</i></dt> 
<dd>The ID with which you will refer to the new Damage object, created by <i>xcb_generate_id</i>.</dd> 
<dt><i>drawable</i></dt> 
<dd>The ID of the drawable to be monitored.</dd> 
<dt><i>level</i></dt> 
<dd>The level of detail to be provided in Damage events.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This creates a Damage object to monitor changes to a drawable, and specifies the level of detail to be reported for changes.</p>
<p>We call changes made to pixel contents of windows and pixmaps 'damage' throughout this extension.</p>
<p>Damage accumulates as drawing occurs in the drawable. Each drawing operation are guaranteed to include the set of pixels modified by each operation, but may include significantly more than just those pixels. The desire is for the damage to strike a balance between the number of rectangles reported and the extraneous area included. A reasonable goal is for each primitive object drawn (line, string, rectangle) to be represented as a single rectangle and for the damage area of the operation to be the union of these rectangles.</p>
<p>The DAMAGE extension allows applications to either receive the raw rectangles as a stream of events, or to have them partially processed within the X server to reduce the amount of data transmitted as well as reduce the processing latency once the repaint operation has started.</p>
<p>The Damage object holds any accumulated damage region and reflects the relationship between the drawable selected for damage notification and the drawable for which damage is tracked.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_void_cookie_t</i>. Errors (if any) have to be handled in the event loop.</p>
<p>If you want to handle errors directly with <i>xcb_request_check</i> instead, use <i>xcb_damage_create_checked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from damage.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
