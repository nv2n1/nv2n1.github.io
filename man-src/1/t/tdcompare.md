---
title: "tdcompare(1)"
name: "tdcompare"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tdcompare/"
description: "tdcompare – compare two recordings of a terminal program"
---

<p>tdcompare – compare two recordings of a terminal program</p> <h2>SYNOPSIS</h2>
<pre><code>tdcompare [OPTIONS]... OLD NEW</code></pre><h2>DESCRIPTION</h2>
<p><b>tdcompare</b> compares two recordings of a terminal program to determine whether they represent the same output. The comparison can be both at the input/output level, or at the visual level. When comparing at the input/output level, the difference will be reported as line numbers in the <i>OLD</i> and <i>NEW</i> files. For visual comparisons, a textual description of the first difference can be produced, and a picture of the first different terminal state can be written (if <b>termdebug</b> was compiled with Cairo support).</p>
<p><b>tdcompare</b> is useful to verify that a new recording of the same program produced the same result. To do on-line verification, use <b>tdreplay</b>(1) instead.</p> <h2>OPTIONS</h2>
<p><b>tdcompare</b> accepts the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and copyright information.</dd> 
<dt><b>-v</b>, <b>--visual-compare</b></dt> 
<dd>Check for visual equality, rather than exact input/output behaviour. (Requires a build with ncurses support.)</dd> 
<dt><b>-D</b>, <b>--describe</b></dt> 
<dd>Write a description of the first visual difference encountered. Only useful with <b>-v</b>/<b>--visual-compare</b>. (Requires a build with ncurses support.)</dd> 
<dt><b>-p</b> <i>name</i>, <b>--picture</b>=<i>name</i></dt> 
<dd>Write a picture of the difference to <i>name</i>. Only useful with <b>-v</b>/<b>--visual-compare</b>. (Requires a build with ncurses and Cairo support.)</dd> 
<dt><b>-f</b> <i>font</i>, <b>--font</b>=<i>font</i></dt> 
<dd>Use <i>font</i> to show text in generated pictures. Only useful with <b>-p</b>/<b>--picture</b> or <b>-P</b>/<b>--picture-series</b>. (Requires a build with ncurses and Cairo support.)</dd> 
<dt><b>-W</b> <i>width</i>, <b>--cell-width</b>=<i>width</i></dt> 
<dd>Use cells of <i>width</i> pixels wide in generated pictures. Only useful with <b>-p</b>/<b>--picture</b> or <b>-P</b>/<b>--picture-series</b>. (Requires a build with ncurses and Cairo support.)</dd> 
<dt><b>-H</b> <i>height</i>, <b>--cell-height</b>=<i>height</i></dt> 
<dd>Use cells of <i>height</i> pixels wide in generated pictures. Only useful with <b>-p</b>/<b>--picture</b> or <b>-P</b>/<b>--picture-series</b>. (Requires a build with ncurses and Cairo support.)</dd> 
<dt><b>-P</b> <i>name</i>, <b>--picture-series</b>=<i>name</i></dt> 
<dd>Create a series of pictures, representing the different visual steps in the client interface, using <i>name</i> as the file name template. <i>name</i> is a <b><a href="/docs/linux/man/3-printf/">printf</a></b>(3) format string, where a single d-type conversion is required. (Requires a build with ncurses and Cairo support.)</dd> 
<dt><b>-s</b>, <b>--stop-on-difference</b></dt> 
<dd>Stop when the first visual difference is found. Only valid with <b>-P</b>/<b>--picture-series</b>.</dd>
</dl>
<p>To stop <b>tdcompare</b> from interpreting file names that start with a dash as options, one can specify a double dash (--) after which tdreplay will interpret any following arguments as files to read.</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>termdebug</b> &lt;http://os.ghalkes.nl/termdebug&gt;. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;termdebug@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010,2012-2013 G.P. Halkes <br/> <b>termdebug</b> is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/termdebug.</p> <h2>SEE ALSO</h2>
<p><b>termdebug</b>(1), <b>tdrecord</b>(1), <b>tdrerecord</b>(1), <b>tdview</b>(1), <b>tdreplay</b>(1)</p>
