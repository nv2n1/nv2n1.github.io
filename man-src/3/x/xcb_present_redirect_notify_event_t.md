---
title: "xcb_present_redirect_notify_event_t(3)"
name: "xcb_present_redirect_notify_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_present_redirect_notify_event_t/"
description: "xcb_present_redirect_notify_event_t -"
---

<p>xcb_present_redirect_notify_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/present.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_present_redirect_notify_event_t {
    uint8_t             response_type;
    uint8_t             extension;
    uint16_t            sequence;
    uint32_t            length;
    uint16_t            event_type;
    uint8_t             update_window;
    uint8_t             pad0;
    xcb_present_event_t event;
    xcb_window_t        event_window;
    xcb_window_t        window;
    xcb_pixmap_t        pixmap;
    uint32_t            serial;
    uint32_t            full_sequence;
    xcb_xfixes_region_t valid_region;
    xcb_xfixes_region_t update_region;
    xcb_rectangle_t     valid_rect;
    xcb_rectangle_t     update_rect;
    int16_t             x_off;
    int16_t             y_off;
    xcb_randr_crtc_t    target_crtc;
    xcb_sync_fence_t    wait_fence;
    xcb_sync_fence_t    idle_fence;
    uint32_t            options;
    uint8_t             pad1[4];
    uint64_t            target_msc;
    uint64_t            divisor;
    uint64_t            remainder;
} xcb_present_redirect_notify_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_PRESENT_REDIRECT_NOTIFY</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>extension</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>length</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_type</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>update_window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>event_window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>window</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>pixmap</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>serial</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>full_sequence</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>valid_region</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>update_region</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>valid_rect</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>update_rect</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>x_off</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>y_off</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>target_crtc</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>wait_fence</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>idle_fence</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>options</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>target_msc</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>divisor</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>remainder</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from present.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
