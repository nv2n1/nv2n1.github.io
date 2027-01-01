---
title: "al_inhibit_screensaver(3)"
name: "al_inhibit_screensaver"
section: "3"
letter: "a"
url: "/docs/linux/man/3-al_inhibit_screensaver/"
description: "al_inhibit_screensaver – Allegro 5 API"
---

<p>al_inhibit_screensaver – Allegro 5 API</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include &lt;allegro5/allegro.h&gt;
bool al_inhibit_screensaver(bool inhibit)
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>This function allows the user to stop the system screensaver from starting up if true is passed, or resets the system back to the default state (the state at program start) if false is passed. It returns true if the state was set successfully, otherwise false.</p>
