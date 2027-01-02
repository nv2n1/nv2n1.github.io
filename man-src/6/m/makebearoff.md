---
title: "makebearoff(6)"
name: "makebearoff"
section: "6"
letter: "m"
url: "/docs/linux/man/6-makebearoff/"
description: "makebearoff – generate a GNU Backgammon bearoff database"
---

<p>makebearoff – generate a GNU Backgammon bearoff database</p> <h2>SYNOPSIS</h2>
<pre><code>makebearoff [-HCcgnh] -f filename [-t PxC] [-o P] [-s cache-size] [-O filename]</code></pre><h2>DESCRIPTION</h2>
<p><b>makebearoff</b> generates GNU Backgammon bearoff databases, which are used to improve play in the endgame. It can generate either two-sided (exact) databases that tell precisely the chance of winning or one-sided (approximate) databases that provide a variety of probabilities looking at each side independently.</p>
<p>Bearoff databases can get quite large and can take a significant amount of time to generate for large numbers of chequers and/or points.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b> <i>filename</i>, <b>--outfile</b> <i>filename</i></dt> 
<dd>Write the bearoff database to <i>filename</i>. This option must be given.</dd> 
<dt><b>-t</b> <i>P</i>x<i>C</i>, <b>--two-sided </b><i>P</i>x<i>C</i></dt> 
<dd>Generate a two-sided bearoff database for <i>P</i> points and <i>C</i> chequers for each player. Be warned that the size of the database grows rapidly with larger numbers of points and chequers.</dd> 
<dt><b>-o</b> <i>P</i>, <b>--one-sided</b> <i>P</i></dt> 
<dd>Generate a one-sided bearoff database for <i>P</i> points. One-sided bearoff databases are always generated for up to fifteen chequers.</dd> 
<dt><b>-s</b> <i>N</i>, <b>--xhash-size</b> <i>N</i></dt> 
<dd>Use a memory cache of size <i>N</i> while building the database. If the cache is smaller than the database size, database generation will be slower due to disk writes.</dd> 
<dt><b>-O</b> <i>filename</i>, <b>--old-bearoff</b> <i>filename</i></dt> 
<dd>Reuse an already generated bearoff database. Any needed data already in this database will just be copied without regenerating it.</dd> 
<dt><b>-H</b>, <b>--no-header</b></dt> 
<dd>Do not write the normal bearoff database header.</dd> 
<dt><b>-C</b>, <b>--no-cubeful</b></dt> 
<dd>Do not calculate cubeful equities for two-sided databases.</dd> 
<dt><b>-c</b>, <b>--no-compress</b></dt> 
<dd>Do not compress one-sided databases.</dd> 
<dt><b>-g</b>, <b>--no-gammons</b></dt> 
<dd>Do not include gammon distributions in one-sided databases.</dd> 
<dt><b>-n</b>, <b>--normal-dist</b></dt> 
<dd>Rather than storing exact probabilities, approximate probabilities in a one-sided database with a normal distribution.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display usage and exit.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To generate a two-sided database for up to eight chequers on six points:</p>

<pre>    makebearoff -t 6x8 -f gnubg_ts.bd</pre>
<p>Note that this database is 72MB in size. To generate a one-sided database for up to fifteen chequers on ten points:</p>

<pre>    makebearoff -o 10 -f gnubg_os.bd</pre>
<p>Note that this database is 118MB in size.</p> <h2>SEE ALSO</h2>
<p><i>gnubg</i>(6), <i>bearoffdump</i>(6)</p> <h2>AUTHORS</h2>
<p>Joseph Heled, Øystein Johansen, Jørn Thyssen, and Gary Wong, with the assistance of many others &lt;bug-gnubg@gnu.org&gt;.</p>
<p>This manual page was written by Russ Allbery &lt;rra@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others). It may be redistributed and/or modified under the terms of version 2 of the GNU General Public License as published by the Free Software Foundation (the same license as GNU Backgammon).</p>
