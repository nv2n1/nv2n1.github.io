---
title: "xcb_circulate_notify_event_t(3)"
name: "xcb_circulate_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_circulate_notify_event_t/"
description: "xcb_circulate_notify_event_t – NOT YET DOCUMENTED"
---

<p>xcb_circulate_notify_event_t – NOT YET DOCUMENTED</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_circulate_notify_event_t {
    uint8_t      response_type;
    uint8_t      pad0;
    uint16_t     sequence;
    xcb_window_t event;
    xcb_window_t window;
    uint8_t      pad1[4];
    uint8_t      place;
    uint8_t      pad2[3];
} xcb_circulate_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_CIRCULATE_REQUEST</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>event</i></dt> 
<dd>Either the restacked window or its parent, depending on whether <i>StructureNotify</i> or <i>SubstructureNotify</i> was selected.</dd> 
<dt><i>window</i></dt> 
<dd>The restacked window.</dd> 
<dt><i>place</i></dt> 

</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3), <b><a href="/docs/linux/man/3-xcb_circulate_window/">xcb_circulate_window</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
