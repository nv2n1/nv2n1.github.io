---
title: "dr_watch(1)"
name: "dr_watch"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dr_watch/"
description: "dr_watch – execute a program periodically, showing output fullscreen"
---

<p>dr_watch – execute a program periodically, showing output fullscreen</p> <h2>SYNOPSIS</h2>
<pre><code>dr_watch command</code></pre><h2>DESCRIPTION</h2><p>dr_watch behaves like <a href="/docs/linux/man/1-watch/">watch</a>(1): it runs command repeatedly, displaying its output. By defaults, it executes &quot;sleep 2&quot; before it refreshes the program's output: it behaves as watch. However, unlike watch, it supports refreshing the screen when some external command, passed in the DR_SLEEP_CMD environment variable, exits. If DR_NICE_WATCH is set to &quot;false&quot;, it tests whether <a href="/docs/linux/man/1-watch/">watch</a>(1) is available on the system and runs it if found.</p> <h2>ENVIRONMENT</h2><p>dr_watch honors integer DR_SLEEP: number of seconds to wait between execution; DR_SLEEP_CMD: e.g. 'sleep 5' or 'mpc idle'; and DR_NICE_WATCH: set this to &quot;false&quot; if you prefer traditional watch over our reimplementation.</p> <h2>COPYRIGHT AND LICENSE</h2><p>This manpage is copyright 2009, 2011, 2012, 2018 Joost van Baal-Ilić &lt;joostvb-draai@mdcc.cx&gt;. Draai is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License, as published by the Free Software Foundation, either version 3 of the License, or (at your option) any later version. This program is distributed WITHOUT ANY WARRANTY. You should have received a copy of the GNU General Public License along with draai. If not, see http://www.gnu.org/licenses/.</p> <h2>AUTHOR</h2><p>Joost van Baal-Ilić &lt;joostvb-draai@mdcc.cx&gt;</p>
