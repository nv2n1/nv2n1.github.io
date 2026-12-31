---

title: "rcvpack(1)"
name: "rcvpack"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcvpack/"
description: "rcvpack – append an email from standard input to a file"
---

<p>rcvpack – append an email from standard input to a file</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/rcvpack [-help] [-version] file [-mbox] [-mmdf]</code></pre><h2>DESCRIPTION</h2>
<p><b>rcvpack</b> appends a copy of a message to the file specified on its command line.</p>
<p>If the <b>-mbox</b> switch is given (the default), messages are separated by mbox (uucp) style delimiters. This is the format used by most mail clients (elm, mailx, etc.).</p>
<p>Alternatively, if the <b>-mmdf</b> switch is given, messages are separated by mmdf style delimiters, each message being separated by four CTRL-A's and a newline.</p>
<p><b>rcvpack</b> will correctly lock and unlock the file to serialize access when running multiple copies of <b>rcvpack</b>.</p>
<p>In general, <b>rcvpack</b> has been rendered obsolete by the <b>file</b> action of <b>slocal</b>, although it may still have some use in shell scripts.</p> <h2>FILES</h2>
<pre>^/etc/nmh/mts.conf~^nmh mts configuration file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-rcvdist/">rcvdist</a></i>(1), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1), <i><a href="/docs/linux/man/1-rcvtty/">rcvtty</a></i>(1), <i><a href="/docs/linux/man/1-slocal/">slocal</a></i>(1)</p> <h2>BUGS</h2>
<p>Only two return codes are meaningful, others should be.</p>
