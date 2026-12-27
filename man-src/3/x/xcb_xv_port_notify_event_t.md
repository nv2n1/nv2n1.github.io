---
title: "xcb_xv_port_notify_event_t(3)"
name: "xcb_xv_port_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xv_port_notify_event_t/"
description: "xcb_xv_port_notify_event_t -"
---

<p>xcb_xv_port_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xv.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xv_port_notify_event_t {
    uint8_t         response_type;
    uint8_t         pad0;
    uint16_t        sequence;
    xcb_timestamp_t time;
    xcb_xv_port_t   port;
    xcb_atom_t      attribute;
    int32_t         value;
} xcb_xv_port_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XV_PORT_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>port</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>attribute</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>value</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xv.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
