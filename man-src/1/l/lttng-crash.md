---
title: "lttng-crash(1)"
name: "lttng-crash"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lttng-crash/"
description: "lttng-crash – Recover and read LTTng trace buffers in the event of a crash"
---

<p>lttng-crash – Recover and read LTTng trace buffers in the event of a crash</p> <h2>SYNOPSIS</h2>
<pre><code>lttng-crash [--extract=DIR | --viewer=READER] [-verbose]... SHMDIR</code></pre><h2>DESCRIPTION</h2>
<p>The <i>Linux Trace Toolkit: next generation</i> &lt;https://lttng.org/&gt; is an open-source software package used for correlated tracing of the Linux kernel, user applications, and user libraries.</p>
<p>LTTng consists of Linux kernel modules (for Linux kernel tracing) and dynamically loaded libraries (for user application and library tracing).</p>
<p>The <b>lttng-crash</b> command-line tool recovers LTTng trace buffers in the event of a system crash.</p>
<p><b>lttng-crash</b> reads files within the directory <i>SHMDIR</i> and does one of:</p>
<p>Without the <b>--extract</b> option</p>
<p>Launches a trace reader (see the <b>--viewer</b> option) to view the recovered traces.</p>
<p>With the <b>--extract</b>=<i>DIR</i> option</p>
<p>Extracts the files as uncorrupted LTTng traces to the <i>DIR</i> directory.</p>
<p><i>SHMDIR</i> is the directory specified as the argument of the <b>--shm-path</b> option of the <b>lttng-create</b>(1) command used to create the recording session for which to recover the traces.</p> <h2>OPTIONS</h2>
<p><b>-x</b> <i>DIR</i>, <b>--extract</b>=<i>DIR</i></p>
<p>Extract recovered traces to the directory <i>DIR</i>; do NOT execute any trace reader.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Increase verbosity.</p><p>Specify this option up to three times to get more levels of verbosity.</p> <p><b>-e</b> <i>READER</i>, <b>--viewer</b>=<i>READER</i></p>
<p>Use the trace reader <i>READER</i> to read the trace buffers.</p><p><i>READER</i> is the absolute path to the reader command to use, and it can contain command arguments as well. <b>lttng-crash</b> passes the trace directory paths to the <i>READER</i> command as its last arguments.</p>
<p>Without this option, <b>lttng crash</b> uses <b>babeltrace2</b>(1) if it’s available. Otherwise, it tries to use <b><a href="/docs/linux/man/1-babeltrace/">babeltrace</a></b>(1).</p> <h3>Program information</h3>
<p><b>-h</b>, <b>--help</b></p>
<p>Show help.</p><p>This option attempts to launch <b>/usr/bin/man</b> to view this manual page. Override the manual pager path with the <b>LTTNG_MAN_BIN_PATH</b> environment variable.</p> <p><b>--list-options</b></p>
<p>List available command options and quit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Show version and quit.</p> <h2>EXIT STATUS</h2>
<p><b>0</b></p>
<p>Success</p>
<p><b>1</b></p>
<p>Error</p>
<p><b>3</b></p>
<p>Fatal error</p> <h2>RESOURCES</h2>
<p>•LTTng project website &lt;https://lttng.org&gt;</p>

<p>•LTTng documentation &lt;https://lttng.org/docs&gt;</p>

<p>•LTTng bug tracker &lt;https://bugs.lttng.org&gt;</p>

<p>•Git repositories &lt;https://git.lttng.org&gt;</p>

<p>•GitHub organization &lt;https://github.com/lttng&gt;</p>

<p>•Continuous integration &lt;https://ci.lttng.org/&gt;</p>

<p>•Mailing list &lt;https://lists.lttng.org/&gt; for support and development: <b>lttng-dev@lists.lttng.org</b></p>

<p>•IRC channel &lt;irc://irc.oftc.net/lttng&gt;: <b>#lttng</b> on <b>irc.oftc.net</b></p>

<p>•Mastodon &lt;https://mastodon.social/@lttng&gt;</p> <h2>COPYRIGHT</h2>
<p>This program is part of the LTTng-tools project.</p>
<p>LTTng-tools is distributed under the GNU General Public License version 2 &lt;http://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html&gt;. See the <b>LICENSE</b> &lt;https://github.com/lttng/lttng-tools/blob/master/LICENSE&gt; file for details.</p> <h2>THANKS</h2>
<p>Special thanks to Michel Dagenais and the DORSAL laboratory &lt;http://www.dorsal.polymtl.ca/&gt; at École Polytechnique de Montréal for the LTTng journey.</p>
<p>Also thanks to the Ericsson teams working on tracing which helped us greatly with detailed bug reports and unusual test cases.</p> <h2>SEE ALSO</h2>
<p><b>babeltrace2</b>(1), <b><a href="/docs/linux/man/1-lttng/">lttng</a></b>(1), <b>lttng-create</b>(1)</p>
