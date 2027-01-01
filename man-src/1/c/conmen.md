---
title: "conmen(1)"
name: "conmen"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conmen/"
description: "conmen – a wrapper to aid in ConMan broadcast sessions"
---

<p><b>conmen</b> - a wrapper to aid in ConMan broadcast sessions</p> <h2>SYNOPSIS</h2>
<pre><code>`conmen` [OPTIONS] [CONSOLES]</code></pre><h2>DESCRIPTION</h2>
<p>conmen(1) spawns an xterm for each of the selected consoles and uses the current tty as the broadcast window.</p>
<p>All of the spawned xterm clients are terminated when the broadcast window session is closed.</p> <h2>OPTIONS</h2>
<pre>* `-d` HOST
    Specify server destination.
* `-e` CHAR
    Specify escape character.
* `-f`
    Force connections (console-stealing).
* `-g` QUERY
    Specify nodes matching a genders nodeattr query.
* `-G` SIZE
    Specify xterm geometry (eg, 80x24).
* `-h`
    Display this help.
* `-j`
    Join connections (console-sharing).
* `-L`
    Display license information.
* `-m`
    Monitor connections (read-only).
* `-q`
    Query server about specified console(s).
* `-r`
    Match console names via regex instead of globbing.
* `-V`
    Display version information.</pre> <h2>AUTHOR</h2>
<p>Chris Dunlap <i>cdunlap@llnl.gov</i></p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2007-2013 Lawrence Livermore National Security, LLC.</p>
<p>Copyright (C) 2001-2007 The Regents of the University of California.</p>
<p>UCRL-CODE-2002-009.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-conman/">conman</a>(1), <a href="/docs/linux/man/5-conman-conf/">conman.conf</a>(5), <a href="/docs/linux/man/8-conmand/">conmand</a>(8)</p>
