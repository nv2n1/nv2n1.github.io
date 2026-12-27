---
title: "xcb_xkb_state_notify_event_t(3)"
name: "xcb_xkb_state_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_state_notify_event_t/"
description: "xcb_xkb_state_notify_event_t -"
---

<p>xcb_xkb_state_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xkb_state_notify_event_t {
    uint8_t         response_type;
    uint8_t         xkbType;
    uint16_t        sequence;
    xcb_timestamp_t time;
    uint8_t         deviceID;
    uint8_t         mods;
    uint8_t         baseMods;
    uint8_t         latchedMods;
    uint8_t         lockedMods;
    uint8_t         group;
    int16_t         baseGroup;
    int16_t         latchedGroup;
    uint8_t         lockedGroup;
    uint8_t         compatState;
    uint8_t         grabMods;
    uint8_t         compatGrabMods;
    uint8_t         lookupMods;
    uint8_t         compatLoockupMods;
    uint16_t        ptrBtnState;
    uint16_t        changed;
    xcb_keycode_t   keycode;
    uint8_t         eventType;
    uint8_t         requestMajor;
    uint8_t         requestMinor;
} xcb_xkb_state_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XKB_STATE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>xkbType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>baseMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>latchedMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>lockedMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>group</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>baseGroup</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>latchedGroup</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>lockedGroup</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>compatState</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>grabMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>compatGrabMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>lookupMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>compatLoockupMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ptrBtnState</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changed</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>keycode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>eventType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>requestMajor</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>requestMinor</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
