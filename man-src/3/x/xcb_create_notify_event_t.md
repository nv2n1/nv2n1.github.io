---
title: "xcb_create_notify_event_t(3)"
name: "xcb_create_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_create_notify_event_t/"
description: "xcb_create_notify_event_t -"
---

<p>xcb_create_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_create_notify_event_t {
    uint8_t      response_type;
    uint8_t      pad0;
    uint16_t     sequence;
    xcb_window_t parent;
    xcb_window_t window;
    int16_t      x;
    int16_t      y;
    uint16_t     width;
    uint16_t     height;
    uint16_t     border_width;
    uint8_t      override_redirect;
    uint8_t      pad1;
} xcb_create_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_CREATE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>parent</i></dt> 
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
<dt><i>border_width</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>override_redirect</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
