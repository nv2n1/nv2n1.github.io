---
title: "xcb_dpms_info_notify_event_t(3)"
name: "xcb_dpms_info_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dpms_info_notify_event_t/"
description: "xcb_dpms_info_notify_event_t –"
---

<p>xcb_dpms_info_notify_event_t –</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dpms.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_dpms_info_notify_event_t {
    uint8_t         response_type;
    uint8_t         extension;
    uint16_t        sequence;
    uint32_t        length;
    uint16_t        event_type;
    uint8_t         pad0[2];
    xcb_timestamp_t timestamp;
    uint16_t        power_level;
    uint8_t         state;
    uint8_t         pad1[21];
} xcb_dpms_info_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_DPMS_INFO_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>extension</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>length</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_type</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>power_level</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>state</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from dpms.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
