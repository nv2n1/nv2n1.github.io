---
title: "al_install_system(3)"
name: "al_install_system"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_install_system/"
description: "al_install_system – Allegro 5 API"
---

<p>al_install_system – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_install_system(int version, int (*atexit_ptr)(void (*)(void)))
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>Initialize the Allegro system. No other Allegro functions can be called before this (with one or two exceptions).</p>
<p>The version field should always be set to ALLEGRO_VERSION_INT.</p>
<p>If atexit_ptr is non-NULL, and if hasn’t been done already, al_uninstall_system(3alleg5) will be registered as an atexit function.</p>
<p>Returns true if Allegro was successfully initialized by this function call (or already was initialized previously), false if Allegro cannot be used. A common reason for this function to fail is when the version of Allegro you compiled your game against is not compatible with the version of the shared libraries that were found on the system.</p>
<p>The version compatibility check works as follows. Let A = xa.ya.za.* be the version of Allegro you compiled with, and B = xb.yb.zb.* be the version of Allegro found in the system shared library.</p>
<p>If you defined ALLEGRO_UNSTABLE before including Allegro headers, then version A is compatible with B only if xa.ya.za = xb.yb.zb. Otherwise, A is compatible with B only if xa.ya = xb.yb.</p> <h2>SEE ALSO</h2>
<p>al_init(3alleg5)</p>
