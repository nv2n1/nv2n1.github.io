---
title: "s3dw_focus(3)"
name: "s3dw_focus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3dw_focus/"
description: "s3dw_focus – give widget focus"
---

<p>s3dw_focus – give widget focus</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3dw.h&gt;
void s3dw_focus(s3dw_widget *focus);</code></pre><h2>DESCRIPTION</h2>
<p>Gives focus to the widget, relative to its parent. That means you can focus a surface, and each surface can focus one of its element, e.g. an input field. Should be casted with S3DWIDGET().</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
