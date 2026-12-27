---
title: "xcb_input_gesture_pinch_begin_event_t(3)"
name: "xcb_input_gesture_pinch_begin_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_input_gesture_pinch_begin_event_t/"
description: "xcb_input_gesture_pinch_begin_event_t –"
---

<p>xcb_input_gesture_pinch_begin_event_t –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xinput.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_input_gesture_pinch_begin_event_t {
    uint8_t                   response_type;
    uint8_t                   extension;
    uint16_t                  sequence;
    uint32_t                  length;
    uint16_t                  event_type;
    xcb_input_device_id_t     deviceid;
    xcb_timestamp_t           time;
    uint32_t                  detail;
    xcb_window_t              root;
    xcb_window_t              event;
    xcb_window_t              child;
    uint32_t                  full_sequence;
    xcb_input_fp1616_t        root_x;
    xcb_input_fp1616_t        root_y;
    xcb_input_fp1616_t        event_x;
    xcb_input_fp1616_t        event_y;
    xcb_input_fp1616_t        delta_x;
    xcb_input_fp1616_t        delta_y;
    xcb_input_fp1616_t        delta_unaccel_x;
    xcb_input_fp1616_t        delta_unaccel_y;
    xcb_input_fp1616_t        scale;
    xcb_input_fp1616_t        delta_angle;
    xcb_input_device_id_t     sourceid;
    uint8_t                   pad0[2];
    xcb_input_modifier_info_t mods;
    xcb_input_group_info_t    group;
    uint32_t                  flags;
} xcb_input_gesture_pinch_begin_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_INPUT_GESTURE_PINCH_END</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>extension</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>length</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_type</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceid</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>detail</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>child</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>full_sequence</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>delta_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>delta_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>delta_unaccel_x</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>delta_unaccel_y</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>scale</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>delta_angle</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>sourceid</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>group</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>flags</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xinput.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
