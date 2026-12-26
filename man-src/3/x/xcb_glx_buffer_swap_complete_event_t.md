---
title: "xcb_glx_buffer_swap_complete_event_t(3)"
name: "xcb_glx_buffer_swap_complete_event_t"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_glx_buffer_swap_complete_event_t/"
description: "xcb_glx_buffer_swap_complete_event_t -"
---

<p>xcb_glx_buffer_swap_complete_event_t -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/glx.h&gt;</code></pre><h3>Event datastructure</h3><pre><code>typedef struct xcb_glx_buffer_swap_complete_event_t {
    uint8_t            response_type;
    uint8_t            pad0;
    uint16_t           sequence;
    uint16_t           event_type;
    uint8_t            pad1[2];
    xcb_glx_drawable_t drawable;
    uint32_t           ust_hi;
    uint32_t           ust_lo;
    uint32_t           msc_hi;
    uint32_t           msc_lo;
    uint32_t           sbc;
} xcb_glx_buffer_swap_complete_event_t;</code></pre><h2>EVENT FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this event, in this case <i>XCB_GLX_BUFFER_SWAP_COMPLETE</i>. This field is also present in the <i>xcb_generic_event_t</i> and can be used to tell events apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>event_type</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>drawable</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ust_hi</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>ust_lo</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>msc_hi</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>msc_lo</i></dt> 
<dd>NOT YET DOCUMENTED.</dd> 
<dt><i>sbc</i></dt> 
<dd>NOT YET DOCUMENTED.</dd>
</dl>   <h2>AUTHOR</h2>
<p>Generated from glx.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
