---
title: "al_make_temp_file(3)"
name: "al_make_temp_file"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_make_temp_file/"
description: "al_make_temp_file – Allegro 5 API"
---

<p>al_make_temp_file – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
ALLEGRO_FILE *al_make_temp_file(const char *template, ALLEGRO_PATH **ret_path)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Make a temporary randomly named file given a filename `template'.</p>
<p>`template' is a string giving the format of the generated filename and should include one or more capital Xs. The Xs are replaced with random alphanumeric characters, produced using a simple pseudo-random number generator only. There should be no path separators.</p>
<p>If `ret_path' is not NULL, the address it points to will be set to point to a new path structure with the name of the temporary file.</p>
<p>Returns the opened ALLEGRO_FILE(3alleg5) on success, NULL on failure.</p>
