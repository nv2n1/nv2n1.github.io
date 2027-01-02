---
title: "t3keyc(1)"
name: "t3keyc"
section: "1"
letter: "t"
url: "/docs/linux/man/1-t3keyc/"
description: "t3keyc – terminal key sequences database checker"
---

<p><b>t3keyc</b> - terminal key sequences database checker</p> <h2>SYNOPSIS</h2>
<pre><code>t3keyc [&lt;OPTIONS&gt;] &lt;FILE&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>t3keyc</b> checks a terminal key sequence description for use with libt3key. The database files should either be put in the global database (normally /usr/share/libt3key or similar), or in the XDG Data Home directory (found under ~/.local/share/libt3key if $XDG_DATA_HOME is not set).</p> <h2>OPTIONS</h2>
<p><b>t3keyc</b> accepts the following options:</p>
<dl> 
<dt><b>-l</b>, <b>--link</b></dt> 
<dd>Create links for the aliases of the key sequence description, instead of checking.</dd> 
<dt><b>-t</b>, <b>--trace-circular-use</b></dt> 
<dd>Show a trace for circular '_use' references.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Print verbose warning messages.</dd>
</dl> <h2>FORMAT</h2>
<p>The format of the input is documented in the file format.txt located in the documentation directory. On Un*x systems this is usually /usr/share/doc/libt3key-0.2.11.</p>
 <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>libt3key</b> [http://os.ghalkes.nl/libt3key.html]. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;libt3key@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2011-2012,2018 G.P. Halkes <br/> libt3key is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/libt3key.</p>
