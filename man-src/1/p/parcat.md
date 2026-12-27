---
title: "parcat(1)"
name: "parcat"
section: "1"
letter: "p"
url: "/docs/linux/man/1-parcat/"
description: "parcat – cat files or fifos in parallel"
---

<p>parcat – cat files or fifos in parallel</p> <h2>SYNOPSIS</h2>
<pre><code>parcat [--rm] [-#] file(s) [-#] file(s)</code></pre><h2>DESCRIPTION</h2>
<p>GNU <b>parcat</b> reads files or fifos in parallel. It writes full lines so there will be no problem with mixed-half-lines which you risk if you use:</p>

<pre>   (cat file1 &amp; cat file2 &amp;) | ...
</pre>
<p>It is faster than doing:</p>

<pre>   parallel -j0 --lb cat ::: file*
</pre>
<p>Arguments can be given on the command line or passed in on stdin (standard input).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-<b>#</b></dt> 
<dd>Arguments following this will be sent to the file descriptor <b>#</b>. E.g.  <pre>  parcat -1 stdout1 stdout2 -2 stderr1 stderr2
    </pre> <p>will send <i>stdout1</i> and <i>stdout2</i> to stdout (standard output = file descriptor 1), and send <i>stderr1</i> and <i>stderr2</i> to stderr (standard error = file descriptor 2).</p> </dd> 
<dt>--rm</dt> 
<dd>Remove files after opening. As soon as the files are opened, unlink the files.</dd>
</dl> <h2>EXAMPLES</h2> <h3>Simple line buffered output</h3>
<p><b>traceroute</b> will often print half a line. If run in parallel, two instances may half-lines of their output. This can be avoided by saving the output to a fifo and then using <b>parcat</b> to read the two fifos in parallel:</p>

<pre>  mkfifo freenetproject.org.fifo tange.dk.fifo
  traceroute freenetproject.org &gt; freenetproject.org.fifo &amp;
  traceroute tange.dk &gt; tange.dk.fifo &amp;
  parcat --rm *fifo
</pre> <h2>REPORTING BUGS</h2>
<p>GNU <b>parcat</b> is part of GNU <b>parallel</b>. Report bugs to &lt;bug-parallel@gnu.org&gt;.</p> <h2>AUTHOR</h2>
<p>Copyright (C) 2016-2024 Ole Tange, http://ole.tange.dk and Free Software Foundation, Inc.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3 of the License, or at your option any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p> <h3>Documentation license I</h3>
<p>Permission is granted to copy, distribute and/or modify this documentation under the terms of the GNU Free Documentation License, Version 1.3 or any later version published by the Free Software Foundation; with no Invariant Sections, with no Front-Cover Texts, and with no Back-Cover Texts. A copy of the license is included in the file LICENSES/GFDL-1.3-or-later.txt.</p> <h3>Documentation license II</h3>
<p>You are free:</p>
<dl> 
<dt><b>to Share</b></dt> 
<dd>to copy, distribute and transmit the work</dd> 
<dt><b>to Remix</b></dt> 
<dd>to adapt the work</dd>
</dl>
<p>Under the following conditions:</p>
<dl> 
<dt><b>Attribution</b></dt> 
<dd>You must attribute the work in the manner specified by the author or licensor (but not in any way that suggests that they endorse you or your use of the work).</dd> 
<dt><b>Share Alike</b></dt> 
<dd>If you alter, transform, or build upon this work, you may distribute the resulting work only under the same, similar or a compatible license.</dd>
</dl>
<p>With the understanding that:</p>
<dl> 
<dt><b>Waiver</b></dt> 
<dd>Any of the above conditions can be waived if you get permission from the copyright holder.</dd> 
<dt><b>Public Domain</b></dt> 
<dd>Where the work or any of its elements is in the public domain under applicable law, that status is in no way affected by the license.</dd> 
<dt><b>Other Rights</b></dt> 
<dd>In no way are any of the following rights affected by the license:</dd>
</dl> <ul> <li>Your fair dealing or fair use rights, or other applicable copyright exceptions and limitations;</li> <li>The author's moral rights;</li> <li>Rights other persons may have either in the work itself or in how the work is used, such as publicity or privacy rights.</li>
</ul> 
<dl> 
<dt><b>Notice</b></dt> 
<dd>For any reuse or distribution, you must make clear to others the license terms of this work.</dd>
</dl>
<p>A copy of the full license is included in the file as LICENCES/CC-BY-SA-4.0.txt</p> <h2>DEPENDENCIES</h2>
<p>GNU <b>parcat</b> uses Perl.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-cat/">cat</a></b>(1), <b><a href="/docs/linux/man/1-parallel/">parallel</a></b>(1)</p>
