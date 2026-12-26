---
title: "xcb_enter_notify_event_t(3)"
name: "xcb_enter_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_enter_notify_event_t/"
description: "xcb_enter_notify_event_t – the pointer is in a different window"
---

<p>xcb_enter_notify_event_t – the pointer is in a different window</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_enter_notify_event_t {
    uint8_t         response_type;
    uint8_t         detail;
    uint16_t        sequence;
    xcb_timestamp_t time;
    xcb_window_t    root;
    xcb_window_t    event;
    xcb_window_t    child;
    int16_t         root_x;
    int16_t         root_y;
    int16_t         event_x;
    int16_t         event_y;
    uint16_t        state;
    uint8_t         mode;
    uint8_t         same_screen_focus;
} xcb_enter_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_LEAVE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>detail</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root</i></dt> 
<dd>The root window for the final cursor position.</dd> 
<dt><i>event</i></dt> 
<dd>The window on which the event was generated.</dd> 
<dt><i>child</i></dt> 
<dd>If the <i>event</i> window has subwindows and the final pointer position is in one of them, then <i>child</i> is set to that subwindow, <i>XCB_WINDOW_NONE</i> otherwise.</dd> 
<dt><i>root_x</i></dt> 
<dd>The pointer X coordinate relative to <i>root</i>'s origin at the time of the event.</dd> 
<dt><i>root_y</i></dt> 
<dd>The pointer Y coordinate relative to <i>root</i>'s origin at the time of the event.</dd> 
<dt><i>event_x</i></dt> 
<dd>If <i>event</i> is on the same screen as <i>root</i>, this is the pointer X coordinate relative to the event window's origin.</dd> 
<dt><i>event_y</i></dt> 
<dd>If <i>event</i> is on the same screen as <i>root</i>, this is the pointer Y coordinate relative to the event window's origin.</dd> 
<dt><i>state</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mode</i></dt> 
 
<dt><i>same_screen_focus</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>  <h2>SEE ALSO</h2>
<p><b>xcb_generic_event_t</b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
