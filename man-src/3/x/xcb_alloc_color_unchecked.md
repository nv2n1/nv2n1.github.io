---
title: "xcb_alloc_color_unchecked(3)"
name: "xcb_alloc_color_unchecked"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xcb_alloc_color_unchecked/"
description: "xcb_alloc_color – Allocate a color"
---

<p>xcb_alloc_color – Allocate a color</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xcb/xproto.h&gt;</code></pre><h3>Request function</h3><pre><code>xcb_alloc_color_cookie_t xcb_alloc_color(xcb_connection_t *conn, xcb_colormap_t cmap, uint16_t red, uint16_t green, uint16_t blue);</code></pre><h3>Reply datastructure</h3><pre><code>typedef struct xcb_alloc_color_reply_t {
    uint8_t  response_type;
    uint8_t  pad0;
    uint16_t sequence;
    uint32_t length;
    uint16_t red;
    uint16_t green;
    uint16_t blue;
    uint8_t  pad1[2];
    uint32_t pixel;
} xcb_alloc_color_reply_t;</code></pre><h3>Reply function</h3><pre><code>xcb_alloc_color_reply_t *xcb_alloc_color_reply(xcb_connection_t *conn, xcb_alloc_color_cookie_t cookie, xcb_generic_error_t **e);</code></pre><h2>REQUEST ARGUMENTS</h2>
<dl> 
<dt><i>conn</i></dt> 
<dd>The XCB connection to X11.</dd> 
<dt><i>cmap</i></dt> 
<dd>TODO</dd> 
<dt><i>red</i></dt> 
<dd>The red value of your color.</dd> 
<dt><i>green</i></dt> 
<dd>The green value of your color.</dd> 
<dt><i>blue</i></dt> 
<dd>The blue value of your color.</dd>
</dl> <h2>REPLY FIELDS</h2>
<dl> 
<dt><i>response_type</i></dt> 
<dd>The type of this reply, in this case <i>XCB_ALLOC_COLOR</i>. This field is also present in the <i>xcb_generic_reply_t</i> and can be used to tell replies apart from each other.</dd> 
<dt><i>sequence</i></dt> 
<dd>The sequence number of the last request processed by the X11 server.</dd> 
<dt><i>length</i></dt> 
<dd>The length of the reply, in words (a word is 4 bytes).</dd> 
<dt><i>red</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>green</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>blue</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd> 
<dt><i>pixel</i></dt> 
<dd>TODO: NOT YET DOCUMENTED.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Allocates a read-only colormap entry corresponding to the closest RGB value supported by the hardware. If you are using TrueColor, you can take a shortcut and directly calculate the color pixel value to avoid the round trip. But, for example, on 16-bit color setups (VNC), you can easily get the closest supported RGB value to the RGB value you are specifying.</p> <h2>RETURN VALUE</h2>
<p>Returns an <i>xcb_alloc_color_cookie_t</i>. Errors have to be handled when calling the reply function <i>xcb_alloc_color_reply</i>.</p>
<p>If you want to handle errors in the event loop instead, use <i>xcb_alloc_color_unchecked</i>. See <b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a>(3)</b> for details.</p> <h2>ERRORS</h2>
<dl> 
<dt><i>xcb_colormap_error_t</i></dt> 
<dd>The specified colormap <i>cmap</i> does not exist.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xcb-requests/">xcb-requests</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Generated from xproto.xml. Contact xcb@lists.freedesktop.org for corrections and improvements.</p>
