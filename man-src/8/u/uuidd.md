---
title: "uuidd(8)"
name: "uuidd"
section: "8"
letter: "u"
url: "/docs/linux/man/8-uuidd/"
description: "uuidd – UUID generation daemon"
---

<p>uuidd – UUID generation daemon</p> <h2>SYNOPSIS</h2>
<pre><code>uuidd [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>uuidd</b> daemon is used by the UUID library to generate universally unique identifiers (UUIDs), especially time-based UUIDs, in a secure and guaranteed-unique fashion, even in the face of large numbers of threads running on different CPUs trying to grab UUIDs.</p> <h2>OPTIONS</h2>
<p><b>-C</b>, <b>--cont-clock</b>[<b>=</b><i>number</i>[<b>hd</b>]]</p>
<p>Activate continuous clock handling for time-based UUIDs. <b>uuidd</b> could use all possible clock values, beginning with the daemon’s start time. The optional argument can be used to set a value for 'max_clock_offset'. This guarantees that a clock value of a UUID will always be within the range of 'max_clock_offset'.</p><p>The option <b>-C</b> or <b>--cont-clock</b> (without an argument) enables the feature with a default 'max_clock_offset' of 2 hours.</p>
<p>The option <b>-C</b><i>number</i> or <b>--cont-clock=</b><i>number</i> enables the feature with a 'max_clock_offset' of <i>number</i> seconds. In case of an appended <b>h</b> or <b>d</b>, <i>number</i> is understood in hours or days. The minimum value is 60 seconds, the maximum value is 365 days.</p> <p><b>-d</b>, <b>--debug</b></p>
<p>Run <b>uuidd</b> in debugging mode. This prevents <b>uuidd</b> from running as a daemon.</p>
<p><b>-F</b>, <b>--no-fork</b></p>
<p>Do not daemonize using a double-fork.</p>
<p><b>-k</b>, <b>--kill</b></p>
<p>If currently a uuidd daemon is running, kill it.</p>
<p><b>-n</b>, <b>--uuids</b> <i>number</i></p>
<p>When issuing a test request to a running <b>uuidd</b>, request a bulk response of <i>number</i> UUIDs.</p>
<p><b>-P</b>, <b>--no-pid</b></p>
<p>Do not create a pid file.</p>
<p><b>-p</b>, <b>--pid</b> <i>path</i></p>
<p>Specify the pathname where the pid file should be written. By default, the pid file is written to <i>{runstatedir}/uuidd/uuidd.pid</i>.</p>
<p><b>-q</b>, <b>--quiet</b></p>
<p>Suppress some failure messages.</p>
<p><b>-r</b>, <b>--random</b></p>
<p>Test uuidd by trying to connect to a running uuidd daemon and request it to return a random-based UUID.</p>
<p><b>-S</b>, <b>--socket-activation</b></p>
<p>Do not create a socket but instead expect it to be provided by the calling process. This implies <b>--no-fork</b> and <b>--no-pid</b>. This option is intended to be used only with <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1). It needs to be enabled with a configure option.</p>
<p><b>-s</b>, <b>--socket</b> <i>path</i></p>
<p>Make uuidd use this pathname for the unix-domain socket. By default, the pathname used is <i>{runstatedir}/uuidd/request</i>. This option is primarily for debugging purposes, since the pathname is hard-coded in the <b>libuuid</b> library.</p>
<p><b>-T</b>, <b>--timeout</b> <i>number</i></p>
<p>Make <b>uuidd</b> exit after <i>number</i> seconds of inactivity.</p>
<p><b>-t</b>, <b>--time</b></p>
<p>Test <b>uuidd</b> by trying to connect to a running uuidd daemon and request it to return a time-based UUID.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLE</h2>
<p>Start up a daemon, print 42 random keys, and then stop the daemon:</p>
 <pre>uuidd -p /tmp/uuidd.pid -s /tmp/uuidd.socket
uuidd -d -r -n 42 -s /tmp/uuidd.socket
uuidd -d -k -s /tmp/uuidd.socket</pre> <h2>AUTHOR</h2>
<p>The <b>uuidd</b> daemon was written by <i>Theodore Ts’o</i> &lt;tytso@mit.edu&gt;.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-uuid/">uuid</a></b>(3), <b><a href="/docs/linux/man/1-uuidgen/">uuidgen</a></b>(1)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>uuidd</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
