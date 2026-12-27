---
title: "xcb_xkb_names_notify_event_t(3)"
name: "xcb_xkb_names_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_names_notify_event_t/"
description: "xcb_xkb_names_notify_event_t -"
---

<p>xcb_xkb_names_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xkb_names_notify_event_t {
    uint8_t         response_type;
    uint8_t         xkbType;
    uint16_t        sequence;
    xcb_timestamp_t time;
    uint8_t         deviceID;
    uint8_t         pad0;
    uint16_t        changed;
    uint8_t         firstType;
    uint8_t         nTypes;
    uint8_t         firstLevelName;
    uint8_t         nLevelNames;
    uint8_t         pad1;
    uint8_t         nRadioGroups;
    uint8_t         nKeyAliases;
    uint8_t         changedGroupNames;
    uint16_t        changedVirtualMods;
    xcb_keycode_t   firstKey;
    uint8_t         nKeys;
    uint32_t        changedIndicators;
    uint8_t         pad2[4];
} xcb_xkb_names_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XKB_NAMES_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>xkbType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changed</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nTypes</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstLevelName</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nLevelNames</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nRadioGroups</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nKeyAliases</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changedGroupNames</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changedVirtualMods</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstKey</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nKeys</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>changedIndicators</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
