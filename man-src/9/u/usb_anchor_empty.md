---
title: "usb_anchor_empty(9)"
name: "usb_anchor_empty"
section: "9"
letter: "u"
url: "/docs/linux/man/9-usb_anchor_empty/"
description: "usb_anchor_empty - is an anchor empty"
---

usb_anchor_empty - is an anchor empty

<h2>Synopsis</h2>

<pre><code>int usb_anchor_empty(struct usb_anchor *anchor);</code></pre>

<h2>Arguments</h2>

<i>anchor</i>
<dl><dd>the anchor you want to query</dd></dl>

<h2>Return</h2>

1 if the anchor has no urbs associated with it.

<h2>Copyright</h2>


