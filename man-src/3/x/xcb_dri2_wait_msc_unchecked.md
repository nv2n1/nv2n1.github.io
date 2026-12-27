---
title: "xcb_dri2_wait_msc_unchecked(3)"
name: "xcb_dri2_wait_msc_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_dri2_wait_msc_unchecked/"
description: "xcb_dri2_wait_msc -"
---

<p>xcb_dri2_wait_msc -</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/dri2.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_dri2_wait_msc_cookie_t xcb_dri2_wait_msc(xcb_connection_t *conn, xcb_drawable_t drawable, uint32_t target_msc_hi, uint32_t target_msc_lo, uint32_t divisor_hi, uint32_t divisor_lo, uint32_t remainder_hi, uint32_t remainder_lo);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_dri2_wait_msc_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint32_t ust_hi;
    uint32_t ust_lo;
    uint32_t msc_hi;
    uint32_t msc_lo;
    uint32_t sbc_hi;
    uint32_t sbc_lo;
} xcb_dri2_wait_msc_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_dri2_wait_msc_reply_t *xcb_dri2_wait_msc_reply(xcb_connection_t *conn, xcb_dri2_wait_msc_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>drawable</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>target_msc_hi</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>target_msc_lo</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>divisor_hi</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>divisor_lo</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>remainder_hi</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>remainder_lo</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_DRI2_WAIT_MSC</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>ust_hi</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>ust_lo</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>msc_hi</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>msc_lo</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>sbc_hi</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>sbc_lo</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl>  <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_dri2_wait_msc_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_dri2_wait_msc_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_dri2_wait_msc_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<p>This request does never generate any errors.</p>  <h2>AUTHOR</h2>
<p>Generated from dri2.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
