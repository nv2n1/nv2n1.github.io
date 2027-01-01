---
title: "ALLEGRO_LOCKED_REGION(3)"
name: "allegro_locked_region"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_locked_region/"
description: "ALLEGRO_LOCKED_REGION – Allegro 5 API"
---

<p>ALLEGRO_LOCKED_REGION – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef struct ALLEGRO_LOCKED_REGION ALLEGRO_LOCKED_REGION;
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Users who wish to manually edit or read from a bitmap are required to lock it first. The ALLEGRO_LOCKED_REGION structure represents the locked region of the bitmap. This call will work with any bitmap, including memory bitmaps.</p>
<dl> 
 
<dd> <pre>typedef struct ALLEGRO_LOCKED_REGION {
   void *data;
   int format;
   int pitch;
   int pixel_size;
} ALLEGRO_LOCKED_REGION;
    </pre> </dd> 
<dt>•</dt> 
<dd><i>data</i> points to the leftmost pixel of the first row (row 0) of the locked region. For blocked formats, this points to the leftmost block of the first row of blocks.</dd> 
<dt>•</dt> 
<dd><i>format</i> indicates the pixel format of the data.</dd> 
<dt>•</dt> 
<dd><i>pitch</i> gives the size in bytes of a single row (also known as the stride). The pitch may be greater than width * pixel_size due to padding; this is not uncommon. It is also <i>not</i> uncommon for the pitch to be negative (the bitmap may be upside down). For blocked formats, `row' refers to the row of blocks, not of pixels.</dd> 
<dt>•</dt> 
<dd><i>pixel_size</i> is the number of bytes used to represent a single block of pixels for the pixel format of this locked region. For most formats (and historically, this used to be true for all formats), this is just the size of a single pixel, but for blocked pixel formats this value is different.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_lock_bitmap(3alleg5), al_lock_bitmap_region(3alleg5), al_unlock_bitmap(3alleg5), ALLEGRO_PIXEL_FORMAT(3alleg5)</p>
