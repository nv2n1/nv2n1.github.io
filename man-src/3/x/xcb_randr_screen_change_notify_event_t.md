---
title: "xcb_randr_screen_change_notify_event_t(3)"
name: "xcb_randr_screen_change_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_randr_screen_change_notify_event_t/"
description: "xcb_randr_screen_change_notify_event_t -"
---

<p>xcb_randr_screen_change_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/randr.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_randr_screen_change_notify_event_t {
    uint8_t         response_type;
    uint8_t         rotation;
    uint16_t        sequence;
    xcb_timestamp_t timestamp;
    xcb_timestamp_t config_timestamp;
    xcb_window_t    root;
    xcb_window_t    request_window;
    uint16_t        sizeID;
    uint16_t        subpixel_order;
    uint16_t        width;
    uint16_t        height;
    uint16_t        mwidth;
    uint16_t        mheight;
} xcb_randr_screen_change_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_RANDR_SCREEN_CHANGE_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>rotation</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>timestamp</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>config_timestamp</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>root</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>request_window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>sizeID</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>subpixel_order</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>width</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>height</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mwidth</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>mheight</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from randr.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
