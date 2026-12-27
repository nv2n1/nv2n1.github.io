---
title: "xcb_shape_notify_event_t(3)"
name: "xcb_shape_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_shape_notify_event_t/"
description: "xcb_shape_notify_event_t -"
---

<p>xcb_shape_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/shape.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_shape_notify_event_t {
    uint8_t          response_type;
    xcb_shape_kind_t shape_kind;
    uint16_t         sequence;
    xcb_window_t     affected_window;
    int16_t          extents_x;
    int16_t          extents_y;
    uint16_t         extents_width;
    uint16_t         extents_height;
    xcb_timestamp_t  server_time;
    uint8_t          shaped;
    uint8_t          pad0[11];
} xcb_shape_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_SHAPE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>shape_kind</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>affected_window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>extents_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>extents_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>extents_width</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>extents_height</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>server_time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>shaped</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from shape.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
