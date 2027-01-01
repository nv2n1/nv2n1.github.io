---
title: "ALLEGRO_FOR_EACH_FS_ENTRY_RESULT(3)"
name: "allegro_for_each_fs_entry_result"
section: "3"
letter: "a"
url: "/docs/linux/man/3-allegro_for_each_fs_entry_result/"
description: "ALLEGRO_FOR_EACH_FS_ENTRY_RESULT – Allegro 5 API"
---

<p>ALLEGRO_FOR_EACH_FS_ENTRY_RESULT – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
typedef enum ALLEGRO_FOR_EACH_FS_ENTRY_RESULT {
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return values for the callbacks of al_for_each_fs_entry(3alleg5) and for that function itself.</p>
<dl> 
<dt>•</dt> 
<dd>ALLEGRO_FOR_EACH_FS_ENTRY_ERROR - An error ocurred.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_FOR_EACH_FS_ENTRY_OK - Continue normally and recurse into directories.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_FOR_EACH_FS_ENTRY_SKIP - Continue but do NOT recusively descend.</dd> 
<dt>•</dt> 
<dd>ALLEGRO_FOR_EACH_FS_ENTRY_STOP - Stop iterating and return.</dd>
</dl> <h2>SEE ALSO</h2>
<p>al_for_each_fs_entry(3alleg5)</p> <h2>SINCE</h2>
<p>5.1.9</p>
