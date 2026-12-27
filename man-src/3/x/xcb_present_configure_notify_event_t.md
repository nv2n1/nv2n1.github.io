---
title: "xcb_present_configure_notify_event_t(3)"
name: "xcb_present_configure_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_present_configure_notify_event_t/"
description: "xcb_present_configure_notify_event_t -"
---

<p>xcb_present_configure_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/present.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_present_configure_notify_event_t {
    uint8_t             response_type;
    uint8_t             extension;
    uint16_t            sequence;
    uint32_t            length;
    uint16_t            event_type;
    uint8_t             pad0[2];
    xcb_present_event_t event;
    xcb_window_t        window;
    int16_t             x;
    int16_t             y;
    uint16_t            width;
    uint16_t            height;
    int16_t             off_x;
    int16_t             off_y;
    uint32_t            full_sequence;
    uint16_t            pixmap_width;
    uint16_t            pixmap_height;
    uint32_t            pixmap_flags;
} xcb_present_configure_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_PRESENT_CONFIGURE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>extension</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>length</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_type</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>off_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>off_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>full_sequence</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>pixmap_width</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>pixmap_height</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>pixmap_flags</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from present.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
