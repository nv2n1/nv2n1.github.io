---
title: "CAM::PDF::Renderer::TextFB(3)"
name: "cam-pdf-renderer-textfb"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cam-pdf-renderer-textfb/"
description: "CAM::PDF::Renderer::TextFB – Framebuffer for CAM::PDF::Renderer::Text"
---

<p>CAM::PDF::Renderer::TextFB – Framebuffer for CAM::PDF::Renderer::Text</p> <h2>LICENSE</h2>
<p>See CAM::PDF.</p> <h2>SYNOPSIS</h2>
<pre><code>See CAM::PDF::Renderer::Text.</code></pre><h2>DESCRIPTION</h2>
<p>This class is used solely to assist CAM::PDF::Renderer::Text.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>$pkg-&gt;new(width, height)</dt> 
<dd>Creates a new framebuffer.</dd> 
<dt>$self-&gt;add_string($x, $y, $string)</dt> 
<dd>Renders a string on the framebuffer.</dd> 
<dt>$self-&gt;<b>toString()</b></dt> 
<dd>Serializes the framebuffer into a single string that can be easily printed.</dd>
</dl> <h2>AUTHOR</h2>
<p>See CAM::PDF</p>
