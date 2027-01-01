---
title: "al_get_current_directory(3)"
name: "al_get_current_directory"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_get_current_directory/"
description: "al_get_current_directory – Allegro 5 API"
---

<p>al_get_current_directory – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
char *al_get_current_directory(void)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the path to the current working directory, or NULL on failure. The returned path is dynamically allocated and must be destroyed with al_free(3alleg5).</p>
<p>Allegro’s errno is filled in to indicate the error if there is a failure. This function may not be implemented on some (virtual) filesystems.</p> <h2>SEE ALSO</h2>
<p>al_get_errno(3alleg5), al_free(3alleg5)</p>
