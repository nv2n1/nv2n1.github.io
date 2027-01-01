---
title: "al_fclose(3)"
name: "al_fclose"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_fclose/"
description: "al_fclose – Allegro 5 API"
---

<p>al_fclose – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_fclose(ALLEGRO_FILE *f)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Close the given file, writing any buffered output data (if any).</p>
<p>Returns true on success, false on failure. errno is set to indicate the error.</p>
