---
title: "xcb_screensaver_notify_event_t(3)"
name: "xcb_screensaver_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_screensaver_notify_event_t/"
description: "xcb_screensaver_notify_event_t -"
---

<p>xcb_screensaver_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/screensaver.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_screensaver_notify_event_t {
    uint8_t         response_type;
    uint8_t         state;
    uint16_t        sequence;
    xcb_timestamp_t time;
    xcb_window_t    root;
    xcb_window_t    window;
    uint8_t         kind;
    uint8_t         forced;
    uint8_t         pad0[14];
} xcb_screensaver_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_SCREENSAVER_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>state</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>time</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>kind</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>forced</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from screensaver.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
