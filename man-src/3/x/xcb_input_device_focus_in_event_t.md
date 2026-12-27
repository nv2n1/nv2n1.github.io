---
title: "xcb_input_device_focus_in_event_t(3)"
name: "xcb_input_device_focus_in_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_device_focus_in_event_t/"
description: "xcb_input_device_focus_in_event_t -"
---

<p>xcb_input_device_focus_in_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_input_device_focus_in_event_t {
    uint8_t         response_type;
    uint8_t         detail;
    uint16_t        sequence;
    xcb_timestamp_t time;
    xcb_window_t    window;
    uint8_t         mode;
    uint8_t         device_id;
    uint8_t         pad0[18];
} xcb_input_device_focus_in_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_INPUT_DEVICE_FOCUS_OUT</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>detail</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>device_id</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
