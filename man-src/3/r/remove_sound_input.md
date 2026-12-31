---
title: "remove_sound_input(3)"
name: "remove_sound_input"
section: "3"
letter: "r"
url: "/docs/linux/man/3-remove_sound_input/"
description: "remove_sound_input – Cleans up after you are finished with the sound input routines. Allegro game programming library."
---

<p>remove_sound_input – Cleans up after you are finished with the sound input routines. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
void remove_sound_input();</code></pre><h2>DESCRIPTION</h2>
<p>Cleans up after you are finished with the sound input routines. You don't normally need to call this, because remove_sound() and/or allegro_exit() will do it for you.</p>
 <h2>SEE ALSO</h2>
<p><b>install_sound_input</b>(3alleg4), <b>remove_sound</b>(3alleg4), <b>allegro_exit</b>(3alleg4)</p>
