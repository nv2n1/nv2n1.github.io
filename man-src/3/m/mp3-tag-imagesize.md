---
title: "MP3::Tag::ImageSize(3)"
name: "mp3-tag-imagesize"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-imagesize/"
description: "MP3::Tag::ImageSize – extract size info from image files via Image::Size."
---

<p>MP3::Tag::ImageSize – extract size info from image files via Image::Size.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $db = MP3::Tag::ImageSize-&gt;new($filename); # Name of multimedia file</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::ImageSize is designed to be called from the MP3::Tag module.</p>
<p>It implements <b>width()</b>, <b>height()</b> and <b>mime_type()</b> methods (sizes in pixels).</p>
<p>They return &quot;undef&quot; if &quot;Image::Size&quot; is not available, or does not return valid data.</p> <h2>SEE ALSO</h2>
<p>Image::Size, MP3::Tag</p>
