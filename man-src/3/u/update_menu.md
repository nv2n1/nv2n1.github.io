---
title: "update_menu(3)"
name: "update_menu"
section: "3"
letter: "u"
url: "/docs/linux/man/3-update_menu/"
description: "update_menu – Low level function to update a menu player. Allegro game programming library."
---

<p>update_menu – Low level function to update a menu player. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int update_menu(MENU_PLAYER *player);</code></pre><h2>DESCRIPTION</h2>
<p>Updates the status of a menu object returned by init_menu(). Returns TRUE if the menu is still active, or FALSE if it has terminated. Upon a return value of FALSE, it is up to you to call shutdown_menu() or to continue execution.</p>
 <h2>SEE ALSO</h2>
<p><b>init_menu</b>(3alleg4), <b>shutdown_menu</b>(3alleg4), <b>do_menu</b>(3alleg4)</p>
