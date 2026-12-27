---
title: "xcb_xkb_new_keyboard_notify_event_t(3)"
name: "xcb_xkb_new_keyboard_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_new_keyboard_notify_event_t/"
description: "xcb_xkb_new_keyboard_notify_event_t -"
---

<p>xcb_xkb_new_keyboard_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xkb_new_keyboard_notify_event_t {
    uint8_t         response_type;
    uint8_t         xkbType;
    uint16_t        sequence;
    xcb_timestamp_t time;
    uint8_t         deviceID;
    uint8_t         oldDeviceID;
    xcb_keycode_t   minKeyCode;
    xcb_keycode_t   maxKeyCode;
    xcb_keycode_t   oldMinKeyCode;
    xcb_keycode_t   oldMaxKeyCode;
    uint8_t         requestMajor;
    uint8_t         requestMinor;
    uint16_t        changed;
    uint8_t         pad0[14];
} xcb_xkb_new_keyboard_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XKB_NEW_KEYBOARD_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>xkbType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>oldDeviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>minKeyCode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>maxKeyCode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>oldMinKeyCode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>oldMaxKeyCode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>requestMajor</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>requestMinor</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changed</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
