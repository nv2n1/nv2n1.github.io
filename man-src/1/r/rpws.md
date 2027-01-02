---
title: "rpws(1)"
name: "rpws"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rpws/"
description: "rpws – Implements multiple workspaces in ratpoison"
---

<p>rpws – Implements multiple workspaces in ratpoison</p> <h2>SYNOPSIS</h2>
<pre><code> rpws init n [-k] [-a]  - setup rpws with n workspaces.
                            -a sets up command aliases;
                            -k sets up key bindings and aliases.
 rpws dump &lt;fname&gt;      - dumps the current layout to &lt;fname&gt;
 rpws restore &lt;fname&gt;   - restores rpws workspaces from &lt;fname&gt;
 rpws current           - print the current workspace
 rpws help              - this documentation
 rpws n                 - switch to this workspace</code></pre><h2>DESCRIPTION</h2>
<pre> B&lt;rpws&gt; implements multiple workspaces in ratpoison by making calls
 to fdump, freestore.  It was adapted from rpws which comes with
 ratpoison in the contrib directory.
</pre> <h2>USAGE</h2>
<p>Add the following line in ~/.ratpoisonrc</p>

<pre>     exec /path/to/rpws init 6 -k
</pre>
<p>This creates 6 aliases rpws1, rpws2, etc. It also binds the keys M-F1, M-F2, etc to each rpwsN alias. Moreover, rpwsn (Next) and rpwsp (Prev) are created, and C-M-{Right,Left} are bound to rpws{n,p}. Aliases rpwsm1, rpwsm2, etc. and rpwsm{n,p} are used to move the focused window to another workspace.</p>
<p>Full list of keybindings created are:</p>

<pre>    M-F$i           Goto workspace $i
    C-M-Right       Goto Next workspace
    C-M-Left        Goto Prev workspace
    C-M-S-F$i       Move window to workspace $i
    C-M-greater     Move current window to next workspace
    C-M-less        Move current window to prev workspace
</pre> <h2>FILES</h2>
<pre> rpws requires use of a lockfile.  It defaults to using
/tmp/rpws.&lt;UID&gt;.lock but this can be changed by setting the
environment variable RPWS_LOCKFILE to your desired lockfile.
</pre> <h2>AUTHOR</h2>
<pre> Mike O'Connor &lt;stew@vireo.org&gt;
</pre> <h2>COPYRIGHT</h2>
<pre> Copyright (c) 2005 Mike O'Connor
 All rights reserved.
 This program is free software; you can redistribute it and/or
 modify it under the terms of the GNU General Public License
 as published by the Free Software Foundation; either version 2
 of the License, or (at your option) any later version.
 This program is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
 GNU General Public License for more details.
</pre>
