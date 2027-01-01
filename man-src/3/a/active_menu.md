---
title: "active_menu(3)"
name: "active_menu"
section: "3"
letter: "a"
url: "/docs/linux/man/3-active_menu/"
description: "active_menu – Global pointer to the most recent activated menu. Allegro game programming library."
---

<p>active_menu – Global pointer to the most recent activated menu. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
extern MENU *active_menu;</code></pre><h2>DESCRIPTION</h2>
<p>When a menu callback procedure is triggered, this will be set to the menu item that was selected, so your routine can determine where it was called from.</p>
 <h2>SEE ALSO</h2>
<p>, <b>exgui</b>(3alleg4)</p>
