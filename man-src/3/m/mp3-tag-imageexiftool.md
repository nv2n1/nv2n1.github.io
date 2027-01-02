---
title: "MP3::Tag::ImageExifTool(3)"
name: "mp3-tag-imageexiftool"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-imageexiftool/"
description: "MP3::Tag::ImageExifTool – extract size info from image files via Image::ExifTool."
---

<p>MP3::Tag::ImageExifTool – extract size info from image files via Image::ExifTool.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $db = MP3::Tag::ImageExifTool-&gt;new($filename);     # Name of multimedia file</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::ImageExifTool is designed to be called from the MP3::Tag module.</p>
<p>It implements the (standard) methods qw(title track artist album year genre comment), as well as <b>width()</b>, <b>height()</b>, <b>bit_depth()</b>, <b>_duration()</b> and <b>mime_type()</b> methods (sizes in pixels).</p>
<p>Use method &quot;field('FieldName')&quot; to access a particular field provided by &quot;Image::ExifTool&quot;.</p>
<p>These methods return &quot;undef&quot; if &quot;Image::ExifTool&quot; is not available, or does not return valid data.</p>
