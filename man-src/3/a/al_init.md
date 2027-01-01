---
title: "al_init(3)"
name: "al_init"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_init/"
description: "al_init – Allegro 5 API"
---

<p>al_init – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
#define al_init()    (al_install_system(ALLEGRO_VERSION_INT, atexit))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Like al_install_system(3alleg5), but automatically passes in the version and uses the atexit function visible in the current binary.</p> <p>Note: It is typically wrong to call al_init anywhere except the final game binary. In particular, do not call it inside a shared library unless you know what you’re doing. In those cases, it is better to call al_install_system either with a NULL atexit_ptr, or with a pointer to atexit provided by the user of this shared library.</p> <h2>SEE ALSO</h2>
<p>al_install_system(3alleg5)</p>
