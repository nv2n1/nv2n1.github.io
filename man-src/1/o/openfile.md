---
title: "openfile(1)"
name: "openfile"
section: "1"
letter: "o"
url: "/docs/linux/man/1-openfile/"
description: "openfile – open a file with xdg-open in a external program"
---

<p><b>openfile </b>- open a file with xdg-open in a external program <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>openfile file</code></pre><h2>DESCRIPTION</h2>
<p><b>openfile</b> helps open a <i>file</i> with xdg-open from mutt/neomutt in a external program without weird side effects.</p>
<p>It aims to be as simple and functional as possible for the user to associate a <i>file</i> extension with the program that will open it.</p>
<p>It is not necessary to configure a specific program for each extension in mutt/neomutt, because this association will come from your environment settings, controlled by xdg-open.</p>
<p>This program ends up not being exclusive to mutt/neomutt, it can be used by command line in a terminal by the user to open any <i>file</i> in its respective default program, just by using the command as described in the Synopsis field.</p> <h2>SEE ALSO</h2>
<p><b>mw</b>(1), <b><a href="/docs/linux/man/1-xdg-open/">xdg-open</a></b>(1)</p> <h2>AUTHOR</h2>
<p><b>openfile</b> was written by Luke Smith &lt;luke@lukesmith.xyz&gt;.</p>
<p>This manual page was written by Braulio Henrique Marques Souto &lt;braulio@disroot.org&gt; for the Debian project (but may be used by others).</p>
