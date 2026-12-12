---
title: "usb_buffer_dmasync(9)"
name: "usb_buffer_dmasync"
section: "9"
letter: "u"
url: "/docs/linux/man/9-usb_buffer_dmasync/"
description: "usb_buffer_dmasync - synchronize DMA and CPU view of buffer(s)"
---

usb_buffer_dmasync - synchronize DMA and CPU view of buffer(s)

<h2>Synopsis</h2>

<pre><code>void usb_buffer_dmasync(struct urb *urb);</code></pre>

<h2>Arguments</h2>

<i>urb</i>
<dl><dd>urb whose transfer_buffer/setup_packet will be synchronized</dd></dl>

<h2>Copyright</h2>


