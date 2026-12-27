---
title: "xcb_xkb_map_notify_event_t(3)"
name: "xcb_xkb_map_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_map_notify_event_t/"
description: "xcb_xkb_map_notify_event_t -"
---

<p>xcb_xkb_map_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xkb_map_notify_event_t {
    uint8_t         response_type;
    uint8_t         xkbType;
    uint16_t        sequence;
    xcb_timestamp_t time;
    uint8_t         deviceID;
    uint8_t         ptrBtnActions;
    uint16_t        changed;
    xcb_keycode_t   minKeyCode;
    xcb_keycode_t   maxKeyCode;
    uint8_t         firstType;
    uint8_t         nTypes;
    xcb_keycode_t   firstKeySym;
    uint8_t         nKeySyms;
    xcb_keycode_t   firstKeyAct;
    uint8_t         nKeyActs;
    xcb_keycode_t   firstKeyBehavior;
    uint8_t         nKeyBehavior;
    xcb_keycode_t   firstKeyExplicit;
    uint8_t         nKeyExplicit;
    xcb_keycode_t   firstModMapKey;
    uint8_t         nModMapKeys;
    xcb_keycode_t   firstVModMapKey;
    uint8_t         nVModMapKeys;
    uint16_t        virtualMods;
    uint8_t         pad0[2];
} xcb_xkb_map_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XKB_MAP_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>xkbType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ptrBtnActions</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changed</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>minKeyCode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>maxKeyCode</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nTypes</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeySym</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nKeySyms</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyAct</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyActs</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyBehavior</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyBehavior</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstKeyExplicit</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyExplicit</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstModMapKey</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nModMapKeys</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstVModMapKey</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nVModMapKeys</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>virtualMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
