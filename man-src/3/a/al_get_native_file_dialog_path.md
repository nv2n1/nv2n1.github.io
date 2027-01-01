---
title: "al_get_native_file_dialog_path(3)"
name: "al_get_native_file_dialog_path"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_native_file_dialog_path/"
description: "al_get_native_file_dialog_path – Allegro 5 API"
---

<p>al_get_native_file_dialog_path – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro_native_dialog.h&gt;
const char *al_get_native_file_dialog_path(
   const ALLEGRO_FILECHOOSER *dialog, size_t i)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns one of the selected paths with index i. The index should range from 0 to the return value of al_get_native_file_dialog_count(3alleg5) -1.</p> <p><i>Note:</i> On Android, this function returns a content:// Universal Resource Identifier instead of a file path due to the constraints of Scoped Storage. Selected files may be accessed using al_android_open_fd(3alleg5).</p>
