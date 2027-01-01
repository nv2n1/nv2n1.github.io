---
title: "ALLEGRO_DISPLAY_MODE(3)"
name: "allegro_display_mode"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_display_mode/"
description: "ALLEGRO_DISPLAY_MODE – Allegro 5 API"
---

<p>ALLEGRO_DISPLAY_MODE – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_DISPLAY_MODE
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Used for fullscreen mode queries. Contains information about a supported fullscreen modes.</p>
<dl> 
 
<dd> <pre>typedef struct ALLEGRO_DISPLAY_MODE {
   int width;          // Screen width
   int height;         // Screen height
   int format;         // The pixel format of the mode
   int refresh_rate;   // The refresh rate of the mode
} ALLEGRO_DISPLAY_MODE;
    </pre> </dd>
</dl>
<p>The refresh_rate may be zero if unknown.</p>
<p>For an explanation of what format means, see ALLEGRO_PIXEL_FORMAT(3alleg5).</p> <h2>SEE ALSO</h2>
<p>al_get_display_mode(3alleg5)</p>
