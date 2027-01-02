---
title: "xkcdpunk(1)"
name: "xkcdpunk"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xkcdpunk/"
description: "xkcdpunk – Display XKCD comics directly in your terminal"
---

<p><code>xkcdpunk</code> – Display XKCD comics directly in your terminal</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>xkcdpunk</code></td> <td>[-offline] [<var>INPUT ...</var>]</td> </tr>
</table><table> <tr> <td><code>xkcdpunk</code></td> <td><code>-h</code> | <code>--help</code></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>xkcdpunk will display a given xkcd comic and its alt-text directly in your terminal. Without argument, the latest known comic will be displayed. The argument can also be &quot;random&quot; to display a random comic.</p> <h3>Positional arguments</h3> <dl> 
<dt><var>INPUT</var></dt> 
<dd>XKCD number. Besides a number, &quot;latest&quot; and &quot;random&quot; are accepted values. If missing, &quot;latest&quot; is assumed</dd>
</dl> <h3>Keyword arguments</h3> <dl> 
<dt><code>--offline</code></dt> 
<dd>Only access already cached comics and do not download anything. &quot;latest&quot; will fails if no comic cached ever and &quot;random&quot; might fails if not enough cached comics.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>xkcdpunk</code> utility exits 0 on success, and &gt;0 if an error occurs.</p> <h2>SEE ALSO</h2>
<p>ansicat(1), netcache(1), offpunk(1), openk(1), <a href="https://offpunk.net/">https://offpunk.net/</a></p> <h2>AUTHORS</h2>
<p>Lionel Dricot (Ploum) &lt;<a href="mailto:offpunk2">offpunk2</a> <a href="mailto:at">at</a> <a href="mailto:ploum.eu">ploum.eu</a>&gt;</p>
