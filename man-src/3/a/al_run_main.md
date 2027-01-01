---
title: "al_run_main(3)"
name: "al_run_main"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_run_main/"
description: "al_run_main – Allegro 5 API"
---

<p>al_run_main – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
int al_run_main(int argc, char **argv, int (*user_main)(int, char **))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function is useful in cases where you don’t have a main() function but want to run Allegro (mostly useful in a wrapper library). Under Windows and Linux this is no problem because you simply can call al_install_system(3alleg5). But some other system (like OSX) don’t allow calling al_install_system(3alleg5) in the main thread. al_run_main will know what to do in that case.</p>
<p>The passed argc and argv will simply be passed on to user_main and the return value of user_main will be returned.</p>
