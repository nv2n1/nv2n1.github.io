---
title: "t3learnkeys(1)"
name: "t3learnkeys"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t3learnkeys/"
description: "t3learnkeys – learn key sequences for terminal"
---

<p><b>t3learnkeys</b> - learn key sequences for terminal</p> <h2>SYNOPSIS</h2>
<pre><code>t3learnkeys [&lt;OPTIONS&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>t3learnkeys</b> allows easy construction of a database entry for libt3key. It can be used both in automatic mode (for X11 terminals), in which case it generates the key strokes itself, or in manual mode.</p> <h2>OPTIONS</h2>
<p><b>t3learnkeys</b> accepts the following options:</p>
<dl> 
<dt><b>-a</b>, <b>--auto-learn</b></dt> 
<dd>Generate key strokes automatically. Only supported when running in an X11 terminal emulator and support is compiled in.</dd> 
<dt><b>-A</b>, <b>--dont-abort-auto-learn</b></dt> 
<dd>Do not abort on receiving Control-C in auto learn mode.</dd> 
<dt><b>-b</b> &lt;<b>keys</b>&gt;, <b>--block-keys</b>=&lt;<b>keys</b>&gt;</dt> 
<dd>Do not ask for the keys described by <b>keys</b>. <b>keys</b> is a comma separated list of key descriptions. A key description can be either what is printed on the screen when running <b>t3learnkeys</b>, or an identifier as used in the output.</dd> 
<dt><b>-o</b> &lt;<b>output</b>&gt;, <b>--output</b>=&lt;<b>output</b>&gt;</dt> 
<dd>Write the output to &lt;<b>output</b>&gt;, instead of using the value of the TERM environment variable as output file name.</dd> 
<dt><b>-s</b>, <b>--show-only</b></dt> 
<dd>Only show the sequences produced by pressing keys. When using this mode, the <b>t3learnkeys</b> program will not write any files. This mode is primarily intended to find out the sequences sent by specific keys, rather than learning an entire set of keys.</dd>
</dl> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>libt3key</b> [http://os.ghalkes.nl/libt3key.html]. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;libt3key@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2012,2018 G.P. Halkes <br/> libt3key is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/libt3key.</p>
