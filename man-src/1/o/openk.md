---
title: "openk(1)"
name: "openk"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openk/"
description: "openk – universal open (like a punk) for offpunk"
---

<p><code>openk</code> – universal open (like a punk) for offpunk</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>openk</code></td> <td>[-mode <var>MODE</var>] [-linkmode <var>LINKMODE</var>] [-cache-validity <var>CACHE_VALIDITY</var>] [<var>INPUT ...</var>]</td> </tr>
</table><table> <tr> <td><code>openk</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>openk is an universal open command tool that will try to display any file in the pager <a href="/docs/linux/man/1-less/">less</a>(1) after rendering its content with ansicat(1). If that fails, openk will fallback to opening the file with <a href="/docs/linux/man/1-xdg-open/">xdg-open</a>(1). If given an URL as input instead of a path, openk will rely on netcache(1) to get the networked content.</p> <h3>Positional arguments</h3> <dl> 
<dt><var>INPUT</var></dt> 
<dd>path to the file or URL to open.</dd>
</dl> <h3>Keyword arguments</h3> <dl> 
<dt><code>-h</code>, <code>--help</code></dt> 
<dd>Show a help message and exit</dd> 
<dt><code>--mode</code> <var>MODE</var></dt> 
<dd>MODE to use to render to choose between normal (default), full or source</dd> 
<dt><code>--linkmode</code> <var>LINKMODE</var></dt> 
<dd>LINKMODE to use to render links. Available are <code>none</code> (default) and <code>end</code>. This option will not effect render mode source.</dd> 
<dt><code>--cache-validity</code> <code>-CACHE_VALIDITY</code></dt> 
<dd>Maximum age (in second) of the cached version before redownloading a new version.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>openk</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>ansicat(1), migrate-offpunk-cache(1), netcache(1), offpunk(1), <a href="https://offpunk.net/">https://offpunk.net/</a></p> <h2>AUTHORS</h2>
<p>Lionel Dricot (Ploum) &lt;<a href="mailto:offpunk2">offpunk2</a> <a href="mailto:at">at</a> <a href="mailto:ploum.eu">ploum.eu</a>&gt;</p>
