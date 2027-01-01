---
title: "al_change_directory(3)"
name: "al_change_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_change_directory/"
description: "al_change_directory – Allegro 5 API"
---

<p>al_change_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_change_directory(const char *path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Changes the current working directory to `path'.</p>
<p>Returns true on success, false on error.</p>
