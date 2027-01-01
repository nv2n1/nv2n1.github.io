---
title: "al_get_path_drive(3)"
name: "al_get_path_drive"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_path_drive/"
description: "al_get_path_drive – Allegro 5 API"
---

<p>al_get_path_drive – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
const char *al_get_path_drive(const ALLEGRO_PATH *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Return the drive letter on a path, or the empty string if there is none.</p>
<p>The “drive letter” is only used on Windows, and is usually a string like “c:”, but may be something like “\\Computer Name” in the case of UNC (Uniform Naming Convention) syntax.</p>
