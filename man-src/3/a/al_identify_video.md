---
title: "al_identify_video(3)"
name: "al_identify_video"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_identify_video/"
description: "al_identify_video – Allegro 5 API"
---

<p>al_identify_video – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_video.h&gt;
char const *al_identify_video(char const *filename)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This works exactly as al_identify_video_f(3alleg5) but you specify the filename of the file for which to detect the type and not a file handle. The extension, if any, of the passed filename is not taken into account - only the file contents.</p> <h2>SINCE</h2>
<p>5.2.8</p> <h2>SEE ALSO</h2>
<p>al_init_video_addon(3alleg5), al_identify_video_f(3alleg5)</p>
