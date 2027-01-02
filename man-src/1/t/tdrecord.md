---
title: "tdrecord(1)"
name: "tdrecord"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tdrecord/"
description: "tdrecord – record input and output of a terminal program"
---

<p>tdrecord – record input and output of a terminal program</p> <h2>SYNOPSIS</h2>
<pre><code>tdrecord [OPTIONS]... CLIENT [CLIENT OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p><b>tdrecord</b> records the input and output of client. The recording can later be replayed using <b>tdreplay</b>(1) to compare behaviour of different versions of client. Without options, <b>tdrecord</b> will create the recording in the file tdrecord-<i>year</i>-<i>month</i>-<i>day</i>@<i>hour</i>:<i>minute</i>:<i>second</i>.</p> <h2>OPTIONS</h2>
<p><b>tdrecord</b> accepts the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and copyright information.</dd> 
<dt><b>-d</b> <i>dir</i>, <b>--directory</b>=<i>dir</i></dt> 
<dd>Create the recording in directory <i>dir</i>. This option can not be used together with the <b>-o</b>/<b>--output</b> option.</dd> 
<dt><b>-e</b> <i>vars</i>, <b>--environment</b>=<i>vars</i></dt> 
<dd>Save the environment variables indicated by the comma-separated list <i>vars</i> to the recording. These will be set on replay.</dd> 
<dt><b>-o</b> <i>file</i>, <b>--output</b>=<i>file</i></dt> 
<dd>Save the output in <i>file</i>. This option can not be used together with the <b>-d</b>/<b>--directory</b> option.</dd> 
<dt><b>-X</b>, <b>--allow-x11</b></dt> 
<dd>Don't clear the DISPLAY environment variable, to allow communication with X11.</dd>
</dl>
<p>To stop <b>tdrecord</b> from interpreting file names that start with a dash as options, one can specify a double dash (--) after which <b>tdrecord</b> will interpret any following arguments as the client and its options.</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>termdebug</b> &lt;http://os.ghalkes.nl/termdebug&gt;. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;termdebug@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010,2012-2013 G.P. Halkes <br/> <b>termdebug</b> is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/termdebug.</p> <h2>SEE ALSO</h2>
<p><b>termdebug</b>(1), <b>tdreplay</b>(1), <b>tdrerecord</b>(1), <b>tdview</b>(1), <b>tdcompare</b>(1)</p>
