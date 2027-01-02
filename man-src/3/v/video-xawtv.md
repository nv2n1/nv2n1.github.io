---
title: "Video::XawTV(3)"
name: "video-xawtv"
section: "3"
letter: "v"
url: "/docs/linux/man/3-video-xawtv/"
description: "Video::XawTV – read, create and edit .xawtvrc's."
---

<p>Video::XawTV – read, create and edit .xawtvrc's.</p> <h2>SYNOPSIS</h2>
<pre><code>   use Video::XawTV;
   $rc = new Video::XawTV;
   # - or -
   $rc = new Video::XawTV "$HOME{ENV}/.xawtv";
   $rc-&gt;load("otherrcfile");
   $rc-&gt;save;
   $rc-&gt;save("filename");
   $source = $rc-&gt;opt('source');
   $rc-&gt;opt('source') = "Television";
   @channels = $rc-&gt;channels;
   $rc-&gt;channels(@channels);
   print $channels[0]{name};    # Arte
   print $channels[0]{channel}; # E4</code></pre><h2>DESCRIPTION</h2>
<p>Pardon? Ha! Haa! Hahahahahaha!!!</p>
