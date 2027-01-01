---
title: "al_store_state(3)"
name: "al_store_state"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_store_state/"
description: "al_store_state – Allegro 5 API"
---

<p>al_store_state – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>void al_store_state(ALLEGRO_STATE *state, int flags)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Stores part of the state of the current thread in the given ALLEGRO_STATE(3alleg5) object. The flags parameter can take any bit-combination of these flags:</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_NEW_DISPLAY_PARAMETERS - new_display_format, new_display_refresh_rate, new_display_flags</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_NEW_BITMAP_PARAMETERS - new_bitmap_format, new_bitmap_flags</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_DISPLAY - current_display</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_TARGET_BITMAP - target_bitmap</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_BLENDER - blender</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_TRANSFORM - current_transformation</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_PROJECTION_TRANSFORM - current_projection_transformation</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_NEW_FILE_INTERFACE - new_file_interface</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_BITMAP - same as ALLEGRO_STATE_NEW_BITMAP_PARAMETERS and ALLEGRO_STATE_TARGET_BITMAP</dd> 
<dt>•</dt> 
<dd>ALLEGRO_STATE_ALL - all of the above</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_restore_state(3alleg5), ALLEGRO_STATE(3alleg5)</p>
