---
title: "xcb_sync_counter_notify_event_t(3)"
name: "xcb_sync_counter_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_sync_counter_notify_event_t/"
description: "xcb_sync_counter_notify_event_t -"
---

<p>xcb_sync_counter_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/sync.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_sync_counter_notify_event_t {
    uint8_t            response_type;
    uint8_t            kind;
    uint16_t           sequence;
    xcb_sync_counter_t counter;
    xcb_sync_int64_t   wait_value;
    xcb_sync_int64_t   counter_value;
    xcb_timestamp_t    timestamp;
    uint16_t           count;
    uint8_t            destroyed;
    uint8_t            pad0;
} xcb_sync_counter_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_SYNC_COUNTER_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>kind</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>counter</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>wait_value</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>counter_value</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>count</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>destroyed</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from sync.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
