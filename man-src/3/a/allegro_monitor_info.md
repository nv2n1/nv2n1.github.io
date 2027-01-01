---
title: "ALLEGRO_MONITOR_INFO(3)"
name: "allegro_monitor_info"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_monitor_info/"
description: "ALLEGRO_MONITOR_INFO – Allegro 5 API"
---

<p>ALLEGRO_MONITOR_INFO – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_MONITOR_INFO
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Describes a monitor’s size and position relative to other monitors. x1, y1 will be 0, 0 on the primary display. Other monitors can have negative values if they are to the left or above the primary display. x2, y2 are the coordinates one beyond the bottom right pixel, so that x2-x1 gives the width and y2-y1 gives the height of the display.</p>
<dl> 
 
<dd> <pre>typedef struct ALLEGRO_MONITOR_INFO
{
   int x1;
   int y1;
   int x2;
   int y2;
} ALLEGRO_MONITOR_INFO;
    </pre> </dd>
</dl> <h2>SEE ALSO</h2>
<p>al_get_monitor_info(3alleg5)</p>
