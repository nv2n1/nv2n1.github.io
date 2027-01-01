---
title: "al_convert_memory_bitmaps(3)"
name: "al_convert_memory_bitmaps"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_convert_memory_bitmaps/"
description: "al_convert_memory_bitmaps – Allegro 5 API"
---

<p>al_convert_memory_bitmaps – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_convert_memory_bitmaps(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>If you create a bitmap when there is no current display (for example because you have not called al_create_display(3alleg5) in the current thread) and are using the ALLEGRO_CONVERT_BITMAP bitmap flag (which is set by default) then the bitmap will be created successfully, but as a memory bitmap. This function converts all such bitmaps to proper video bitmaps belonging to the current display.</p>
<p>Note that video bitmaps get automatically converted back to memory bitmaps when the last display is destroyed.</p>
<p>This operation will preserve all bitmap flags except ALLEGRO_VIDEO_BITMAP and ALLEGRO_MEMORY_BITMAP.</p> <h2>SINCE</h2>
<p>5.2.0</p> <h2>SEE ALSO</h2>
<p>al_convert_bitmap(3alleg5), al_create_bitmap(3alleg5)</p>
