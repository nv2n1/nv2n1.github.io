---
title: "tdrerecord(1)"
name: "tdrerecord"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tdrerecord/"
description: "tdrerecord – rerecord output of a terminal program"
---

<p>tdrerecord – rerecord output of a terminal program</p> <h2>SYNOPSIS</h2>
<pre><code>tdrerecord [OPTIONS] RECORDING</code></pre><h2>DESCRIPTION</h2>
<p><b>tdrerecord</b> re-records the output of a terminal program, by replaying the input from a recording. This allows a new recording to created based on the same input, after modifying the behaviour of the program. Without options, <b>tdrerecord</b> will create the recording in the file tdrecord-<i>year</i>-<i>month</i>-<i>day</i>@<i>hour</i>:<i>minute</i>:<i>second</i>.</p>
<p><b>Note</b> that <b>tdrerecord</b> does <b>not</b> check whether the output conforms to the recorded output. This can be dangerous as the input may not be in sync with the output. Depending on the possible actions of the program being run this can cause data corruption.</p> <h2>OPTIONS</h2>
<p><b>tdrerecord</b> accepts the following options:</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display a short help message.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Print version and copyright information.</dd> 
<dt><b>-d</b> <i>dir</i>, <b>--directory</b>=<i>dir</i></dt> 
<dd>Create the recording in directory <i>dir</i>. This option can not be used together with the <b>-o</b>/<b>--output</b> option.</dd> 
<dt><b>-o</b> <i>file</i>, <b>--output</b>=<i>file</i></dt> 
<dd>Save the output in <i>file</i>. This option can not be used togehter with the <b>-d</b>/<b>--directory</b> option.</dd> 
<dt><b>-l</b>, <b>--no-strip-location-reports</b></dt> 
<dd>Do not remove ANSI cursor location reports from the recorded client input. These reports are normally generated on request by the client program. Including these in the client input will result in duplicate location reports which is likely to confuse the client. However, in some cases it may be necessary to retain these strings (e.g. if they were not generated in response to a client request).</dd>
</dl>
<p>To stop <b>tdrerecord</b> from interpreting file names that start with a dash as options, one can specify a double dash (--) after which <b>tdrerecord</b> will interpret any following arguments as files to read.</p> <h2>BUGS</h2>
<p>If you think you have found a bug, please check that you are using the latest version of <b>termdebug</b> &lt;http://os.ghalkes.nl/termdebug&gt;. When reporting bugs, please include a minimal example that demonstrates the problem.</p> <h2>AUTHOR</h2>
<p>G.P. Halkes &lt;termdebug@ghalkes.nl&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2010,2012-2013 G.P. Halkes <br/> <b>termdebug</b> is licensed under the GNU General Public License version 3. <br/> For more details on the license, see the file COPYING in the documentation directory. On Un*x systems this is usually /usr/share/doc/termdebug.</p> <h2>SEE ALSO</h2>
<p><b>termdebug</b>(1), <b>tdrecord</b>(1), <b>tdreplay</b>(1), <b>tdview</b>(1), <b>tdcompare</b>(1)</p>
