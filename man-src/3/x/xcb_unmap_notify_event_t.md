---
title: "xcb_unmap_notify_event_t(3)"
name: "xcb_unmap_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_unmap_notify_event_t/"
description: "xcb_unmap_notify_event_t – a window is unmapped"
---

<p>xcb_unmap_notify_event_t – a window is unmapped</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_unmap_notify_event_t {
    uint8_t      response_type;
    uint8_t      pad0;
    uint16_t     sequence;
    xcb_window_t event;
    xcb_window_t window;
    uint8_t      from_configure;
    uint8_t      pad1[3];
} xcb_unmap_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_UNMAP_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>event</i></dt> 
<dd>The reconfigured window or its parent, depending on whether <i>StructureNotify</i> or <i>SubstructureNotify</i> was selected.</dd> 
<dt><i>window</i></dt> 
<dd>The window that was unmapped.</dd> 
<dt><i>from_configure</i></dt> 
<dd>Set to 1 if the event was generated as a result of a resizing of the window's parent when <i>window</i> had a win_gravity of <i>UnmapGravity</i>.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3), <b><a href="/docs/linux/man/3-xcb_unmap_window/">xcb_unmap_window</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
