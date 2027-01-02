---
title: "makeweights(6)"
name: "makeweights"
section: "6"
letter: "m"
url: "/docs/linux/man/6-makeweights/"
description: "makeweights – generate a GNU Backgammon binary weights file"
---

<p>makeweights – generate a GNU Backgammon binary weights file</p> <h2>SYNOPSIS</h2>
<pre><code>makeweights [[-f] output [input]]</code></pre><h2>DESCRIPTION</h2>
<p><b>makeweights</b> generates GNU Backgammon binary weights file from a text input file. By default, it reads input from standard input and writes output to standard output, but input and output files may be specified on the command line. It is only of interest if you want to regenerate the <i>gnubg.wd</i> database from a modified <i>gnubg.weights</i> file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>This option may be given for compatibility with the options of other GNU Backgammon programs but is ignored.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate <i>gnubg.wd</i> from <i>gnubg.weights</i>:</p>

<pre>    makeweights gnubg.wd gnubg.weights</pre> <h2>SEE ALSO</h2>
<p><i>gnubg</i>(6)</p> <h2>AUTHORS</h2>
<p>Joseph Heled, Øystein Johansen, Jørn Thyssen, and Gary Wong, with the assistance of many others &lt;bug-gnubg@gnu.org&gt;.</p>
<p>This manual page was written by Russ Allbery &lt;rra@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It may be redistributed and/or modified under the terms of version 3 or later of the GNU General Public License as published by the Free Software Foundation (the same license as GNU Backgammon).</p>
