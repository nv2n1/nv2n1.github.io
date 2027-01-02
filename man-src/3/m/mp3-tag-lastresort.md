---
title: "MP3::Tag::LastResort(3)"
name: "mp3-tag-lastresort"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mp3-tag-lastresort/"
description: "MP3::Tag::LastResort – Module for using other fields to fill autoinfo fields."
---

<p>MP3::Tag::LastResort – Module for using other fields to fill autoinfo fields.</p> <h2>SYNOPSIS</h2>
<pre><code>  my $mp3extra = MP3::Tag::LastResort::new_with_parent($filename, $parent);
  $comment = $mp3inf-&gt;comment();</code></pre><p>see MP3::Tag</p><h2>DESCRIPTION</h2>
<p>MP3::Tag::LastResort is designed to be called from the MP3::Tag module.</p>
<p>It uses the <b>artist_collection()</b> as <b>comment()</b> if <b>comment()</b> is not otherwise defined.</p>
