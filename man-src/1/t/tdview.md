---
title: "tdview(1)"
name: "tdview"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tdview/"
description: "tdview – show recorded output of a terminal program"
---

<p>tdview – show recorded output of a terminal program</p> <h2>SYNOPSIS</h2>
<pre><code>tdview [OPTIONS] RECORDING</code></pre><h2>DESCRIPTION</h2>
<p><b>tdview</b> shows the recorded output of a terminal program. The recording can be made by either <b>tdrecord</b>(1) or <b>tdrerecord</b>(1).</p> <h2>OPTIONS</h2>
<p><b>tdview</b> accepts the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and copyright information.</dd> 
<dt><b>-k</b><i>delay</i>, <b>--key-delay</b>=<i>delay</i></dt> 
<dd>Set the delay for sending a the next keys to <i>delay</i>. Delay may be either a fixed number of miliseconds, or it may be specified as / (slash) followed by a divisor. When a divisor is specified, all key delays specified in the recording will be divided by the divisor.</dd>
</dl>
<p>To stop <b>tdview</b> from interpreting file names that start with a dash as options, one can specify a double dash (--) after which <b>tdview</b> will interpret any following arguments as files to read.</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>termdebug</b> &lt;http://os.ghalkes.nl/termdebug&gt;. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;termdebug@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010,2012-2013 G.P. Halkes <br/> <b>termdebug</b> is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/termdebug.</p> <h2>SEE ALSO</h2>
<p><b>termdebug</b>(1), <b>tdrecord</b>(1), <b>tdreplay</b>(1), <b>tdrerecord</b>(1), <b>tdcompare</b>(1)</p>
