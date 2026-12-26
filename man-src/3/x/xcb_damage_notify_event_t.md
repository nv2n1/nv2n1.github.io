---
title: "xcb_damage_notify_event_t(3)"
name: "xcb_damage_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_damage_notify_event_t/"
description: "xcb_damage_notify_event_t – the contents of the monitored drawable have changed"
---

<p>xcb_damage_notify_event_t – the contents of the monitored drawable have changed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/damage.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_damage_notify_event_t {
    uint8_t             response_type;
    uint8_t             level;
    uint16_t            sequence;
    xcb_drawable_t      drawable;
    xcb_damage_damage_t damage;
    xcb_timestamp_t     timestamp;
    xcb_rectangle_t     area;
    xcb_rectangle_t     geometry;
} xcb_damage_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_DAMAGE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>level</i></dt> 
<dd>The level of the damage being reported. If the 0x80 bit is set, indicates there are subsequent Damage events being delivered immediately as part of a larger Damage region.</dd> 
<dt><i>drawable</i></dt> 
<dd>The drawable for which damage is being reported.</dd> 
<dt><i>damage</i></dt> 
<dd>The Damage object being used to track the damage.</dd> 
<dt><i>timestamp</i></dt> 
<dd>Time when the event was generated (in milliseconds).</dd> 
<dt><i>area</i></dt> 
<dd>Damaged area of the drawable.</dd> 
<dt><i>geometry</i></dt> 
<dd>Total area of the drawable.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3), <b>xcb_create</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from damage.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
