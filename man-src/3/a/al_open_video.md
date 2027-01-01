---
title: "al_open_video(3)"
name: "al_open_video"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_open_video/"
description: "al_open_video – Allegro 5 API"
---

<p>al_open_video – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
ALLEGRO_VIDEO *al_open_video(char const *filename)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Reads a video file. This does not start playing yet but reads the meta info so you can query e.g. the size or audio rate.</p> <h2>SINCE</h2>
<p>5.1.0</p>
