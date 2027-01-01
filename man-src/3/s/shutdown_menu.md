---
title: "shutdown_menu(3)"
name: "shutdown_menu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-shutdown_menu/"
description: "shutdown_menu – Destroys a menu player object returned by init_menu(). Allegro game programming library."
---

<p>shutdown_menu – Destroys a menu player object returned by init_menu(). Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int shutdown_menu(MENU_PLAYER *player);</code></pre><h2>DESCRIPTION</h2>
<p>Destroys a menu player object returned by init_menu(), returning the index of the menu item that was selected, or -1 if the menu was cancelled (this is the same as the return value from do_menu()).</p>
 <h2>SEE ALSO</h2>
<p><b>init_menu</b>(3alleg4), <b>update_menu</b>(3alleg4)</p>
