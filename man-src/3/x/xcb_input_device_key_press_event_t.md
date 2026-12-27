---
title: "xcb_input_device_key_press_event_t(3)"
name: "xcb_input_device_key_press_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_device_key_press_event_t/"
description: "xcb_input_device_key_press_event_t -"
---

<p>xcb_input_device_key_press_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_input_device_key_press_event_t {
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
    uint8_t         same_screen;
    uint8_t         device_id;
} xcb_input_device_key_press_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_INPUT_PROXIMITY_OUT</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>detail</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>child</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>state</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>same_screen</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>device_id</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
