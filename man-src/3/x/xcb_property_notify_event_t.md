---
title: "xcb_property_notify_event_t(3)"
name: "xcb_property_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_property_notify_event_t/"
description: "xcb_property_notify_event_t – a window property changed"
---

<p>xcb_property_notify_event_t – a window property changed</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_property_notify_event_t {
    uint8_t         response_type;
    uint8_t         pad0;
    uint16_t        sequence;
    xcb_window_t    window;
    xcb_atom_t      atom;
    xcb_timestamp_t time;
    uint8_t         state;
    uint8_t         pad1[3];
} xcb_property_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_PROPERTY_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>window</i></dt> 
<dd>The window whose associated property was changed.</dd> 
<dt><i>atom</i></dt> 
<dd>The property's atom, to indicate which property was changed.</dd> 
<dt><i>time</i></dt> 
<dd>A timestamp of the server time when the property was changed.</dd> 
<dt><i>state</i></dt> 

</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3), <b><a href="/docs/linux/man/3-xcb_change_property/">xcb_change_property</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
