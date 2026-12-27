---
title: "xcb_focus_in_event_t(3)"
name: "xcb_focus_in_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_focus_in_event_t/"
description: "xcb_focus_in_event_t – NOT YET DOCUMENTED"
---

<p>xcb_focus_in_event_t – NOT YET DOCUMENTED</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_focus_in_event_t {
    uint8_t      response_type;
    uint8_t      detail;
    uint16_t     sequence;
    xcb_window_t event;
    uint8_t      mode;
    uint8_t      pad0[3];
} xcb_focus_in_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_FOCUS_OUT</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>detail</i></dt> 
 
<dt><i>event</i></dt> 
<dd>The window on which the focus event was generated. This is the window used by the X server to report the event.</dd> 
<dt><i>mode</i></dt> 

</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
