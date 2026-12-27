---
title: "xcb_xkb_extension_device_notify_event_t(3)"
name: "xcb_xkb_extension_device_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_xkb_extension_device_notify_event_t/"
description: "xcb_xkb_extension_device_notify_event_t -"
---

<p>xcb_xkb_extension_device_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xkb.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_xkb_extension_device_notify_event_t {
    uint8_t         response_type;
    uint8_t         xkbType;
    uint16_t        sequence;
    xcb_timestamp_t time;
    uint8_t         deviceID;
    uint8_t         pad0;
    uint16_t        reason;
    uint16_t        ledClass;
    uint16_t        ledID;
    uint32_t        ledsDefined;
    uint32_t        ledState;
    uint8_t         firstButton;
    uint8_t         nButtons;
    uint16_t        supported;
    uint16_t        unsupported;
    uint8_t         pad1[2];
} xcb_xkb_extension_device_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_XKB_EXTENSION_DEVICE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>xkbType</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>deviceID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>reason</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ledClass</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ledID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ledsDefined</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ledState</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>firstButton</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>nButtons</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>supported</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>unsupported</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from xkb.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
