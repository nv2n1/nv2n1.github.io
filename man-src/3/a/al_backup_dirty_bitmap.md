---
title: "al_backup_dirty_bitmap(3)"
name: "al_backup_dirty_bitmap"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_backup_dirty_bitmap/"
description: "al_backup_dirty_bitmap – Allegro 5 API"
---

<p>al_backup_dirty_bitmap – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
void al_backup_dirty_bitmap(ALLEGRO_BITMAP *bitmap)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>On some platforms, notably Windows Direct3D and Android, textures may be lost at any time for events such as display resize or switching out of the app. On those platforms, bitmaps created without the ALLEGRO_NO_PRESERVE_TEXTURE flag automatically get backed up to system memory every time al_flip_display is called.</p>
<p>This function gives you more control over when your bitmaps get backed up. By calling this function after modifying a bitmap, you can make sure the bitmap is backed up right away instead of during the next flip.</p> <h2>SINCE</h2>
<p>5.2.1</p> <p><i>[Unstable API]:</i> This API is new and subject to refinement.</p> <h2>SEE ALSO</h2>
<p>al_backup_dirty_bitmaps(3alleg5), al_create_bitmap(3alleg5)</p>
