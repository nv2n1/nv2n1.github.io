---
title: "makehyper(6)"
name: "makehyper"
section: "6"
letter: "m"
url: "/docs/linux/man/6-makehyper/"
description: "makehyper – generate a GNU Backgammon Hypergammon position database"
---

<p>makehyper – generate a GNU Backgammon Hypergammon position database</p> <h2>SYNOPSIS</h2>
<pre><code>makehyper [-nh] [-f filename] [-r filename] [-c chequers] [-t threshold]</code></pre><h2>DESCRIPTION</h2>
<p>Hypergammon is a variation of backgammon with a much reduced number of chequers (usually three). It's possible to fully analyse this simplified game and generate a database of position evaluations in order to play perfectly. <b>makehyper</b> generates such a position evaluation database.</p>
<p>Since many of the positions are in contact, it's not possible to generate the database in one pass; instead, <b>makehyper</b> iterates until the position evaluation converges. The convergence threshold can be changed with the <b>-t</b> option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>filename</i>, <b>--outfile</b> <i>filename</i></dt> 
<dd>Write the hypergammon database to <i>filename</i>. Default is &quot;hyper&lt;number of chequers&gt;.bd&quot;, the name expected by GNU Backgammon when using the database.</dd> 
<dt><b>-r</b> <i>filename</i>, <b>--restart</b> <i>filename</i></dt> 
<dd>Restart calculation of the database from the given file, which should be a checkpoint from an earlier run.</dd> 
<dt><b>-c</b> <i>chequers</i>, <b>--chequers</b> <i>chequers</i></dt> 
<dd>Set the number of chequers in the game. The default is 3, for normal 3-chequer hypergammon.</dd> 
<dt><b>-n</b>, <b>--no-checkpoint</b></dt> 
<dd>Do not write a checkpoint file after each iteration.</dd> 
<dt><b>-t</b> <i>threshold</i>, <b>--threshold</b> <i>threshold</i></dt> 
<dd>Set the convergence threshold. The default is 1e-5.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><i>gnubg</i>(6)</p> <h2>AUTHORS</h2>
<p>Joseph Heled, Øystein Johansen, Jørn Thyssen, and Gary Wong, with the assistance of many others &lt;bug-gnubg@gnu.org&gt;.</p>
<p>This manual page was written by Russ Allbery &lt;rra@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It may be redistributed and/or modified under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation (the same license as GNU Backgammon).</p>
