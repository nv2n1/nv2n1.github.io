---

title: "vimdot(1)"
name: "vimdot"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vimdot/"
description: "vimdot – Combined text editor and dot viewer"
---

<p>vimdot – Combined text editor and dot viewer</p> <h2>SYNOPSIS</h2>
<pre><code>vimdot [file]</code></pre><h2>DESCRIPTION</h2>
<p><b>vimdot</b> is a simple script which launches the gvim or vim editor along with a GUI window showing the dot output of the edited file. The dot output window automatically refreshes every time the file is saved in the editor.</p>
<p>If no filename is given, vimdot will use 'noname.gv' and initialize it with an example graph to get you started.</p>
<p>The GUI window (provided by &quot;dot -Txlib&quot;) supports zooming using the mouse scroll-wheel, and panning by holding the scroll-wheel down and dragging.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-vim/">vim</a>(1), <a href="/docs/linux/man/1-dot/">dot</a>(1)</p> <h2>AUTHOR</h2>
<p>vimdot was written by John Ellson &lt;ellson@research.att.com&gt;</p>
<p>This manual page was written by David Claughton &lt;dave@eclecticdave.com&gt;, for the Debian project (but may be used by others).</p>
