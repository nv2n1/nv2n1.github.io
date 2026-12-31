---

title: "rcvtty(1)"
name: "rcvtty"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcvtty/"
description: "rcvtty – report new mail with nmh"
---

<p>rcvtty – report new mail with nmh</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/rcvtty [-help] [-version] [command] [-form formatfile] [-format string] [-width columns] [-bell | -nobell] [-newline | -nonewline] [-biff]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>rcvtty</b> command can be used to report new mail. It is used primarily in conjunction with mail filtering agents such as <b>slocal</b> or <b>procmail</b>.</p>
<p><b>rcvtty</b> executes the named command with the message as its standard input, and writes the resulting output on your terminal.</p>
<p>Alternatively, if no command is specified (or the command is bogus), then <b>rcvtty</b> will instead write a one-line scan listing. The default output format of this scan listing may be overridden by using either the <b>-form</b> <i>formatfile</i> or <b>-format</b> <i>string</i> option, similar to the equivalent options for <b>scan</b> and <b>inc</b>. See <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5) for details.</p>
<p>A newline is output before the message output, and the terminal bell is rung after the output. The <b>-nonewline</b> and <b>-nobell</b> switches will inhibit these functions.</p>
<p>The switch <b>-width</b> <i>columns</i> may be given to specify the width of the scan line. The default is to use the width of the terminal.</p>
<p>In addition to the standard format escapes described in <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <b>rcvtty</b> also recognizes the following additional <i>component</i> escapes:</p>
 <pre>Escape	Returns	Description
body	string	the (compressed) first part of the body
dtimenow	date	the current date
folder	string	the name of the current folder</pre> <p>By default, <b>rcvtty</b> will send its output to every terminal on the local machine that is owned by current user, and that has given write permission as granted by the command <i><a href="/docs/linux/man/1-mesg/">mesg</a></i>(1). If the option <b>-biff</b> is given, then <b>rcvtty</b> will obey the notification status set by the command <i>biff</i>(1) instead.</p> <h2>FILES</h2>
<pre>^/etc/nmh/mts.conf~^nmh mts configuration file
^$HOME/.maildelivery~^The file controlling local delivery
^/etc/nmh/maildelivery~^Rather than the standard file</pre> <h2>CONTEXT</h2>
<p>None</p> <h2>DEFAULTS</h2>
<pre>`<b>-width</b>' defaults to the width of the terminal
`<b>-newline</b>'
`<b>-bell</b>'</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5), <i><a href="/docs/linux/man/1-rcvdist/">rcvdist</a></i>(1), <i><a href="/docs/linux/man/1-rcvpack/">rcvpack</a></i>(1), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1), <i><a href="/docs/linux/man/1-slocal/">slocal</a></i>(1)</p> <h2>BUGS</h2>
<p>Only two return codes are meaningful, others should be.</p>
