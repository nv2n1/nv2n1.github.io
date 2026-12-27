---
title: "xcb_xkb_action_message_event_t(3)"
name: "xcb_xkb_action_message_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_action_message_event_t/"
description: "xcb_xkb_action_message_event_t -"
---

<p>xcb_xkb_action_message_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xkb_action_message_event_t {
    uint8_t           response_type;
    uint8_t           xkbType;
    uint16_t          sequence;
    xcb_timestamp_t   time;
    uint8_t           deviceID;
    xcb_keycode_t     keycode;
    uint8_t           press;
    uint8_t           keyEventFollows;
    uint8_t           mods;
    uint8_t           group;
    xcb_xkb_string8_t message[8];
    uint8_t           pad0[10];
} xcb_xkb_action_message_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XKB_ACTION_MESSAGE</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>xkbType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>keycode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>press</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>keyEventFollows</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>group</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>message</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
