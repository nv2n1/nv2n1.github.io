---
title: "munin-check(8)"
name: "munin-check"
section: "8"
letter: "m"
url: "/docs/linux/man/8-munin-check/"
description: "munin-check – A program to fix permissions of Munin directories and files"
---

<p>munin-check – A program to fix permissions of Munin directories and files</p> <h2>SYNOPSIS</h2>
<pre><code>munin-check [--options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-h|--help</b></dt> 
<dd> <pre> Display usage information.
    </pre> </dd> 
<dt><b>-f|--fix-permissions</b></dt> 
<dd>Fix the permissions of the munin dirs and files.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>munin-check is a utility that fixes the permissions of the munin directories and files.</p>
<p>Note: munin-check needs superuser rights.</p>
<p>Please don't use this script if you are using 'graph_strategy cgi'! It doesn't care about the right permissions for www-data yet...</p> <h2>AUTHOR</h2>
<p>Matthias Schmitz</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2002-2008 Matthias Schmitz.</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
<p>This program is released under the GNU General Public License</p>
