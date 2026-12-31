---

title: "rcvdist(1)"
name: "rcvdist"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rcvdist/"
description: "rcvdist – asynchronously receive and distribute new email"
---

<p>rcvdist – asynchronously receive and distribute new email</p> <h2>SYNOPSIS</h2>
<pre><code>/usr/lib/mh/rcvdist [-help] [-version] [-form formfile] [switches for postproc] address1 ...</code></pre><h2>DESCRIPTION</h2>
<p><b>rcvdist</b> accepts a message on its standard input and resends a copy of the message to all of the addresses listed on its command line.</p>
<p>The format of the Resent-xxx header fields is specified by the form file “<i>rcvdistcomps</i>”. If a file named “<i>rcvdistcomps</i>” exists in the user's nmh directory, it will be used instead of the default file. You may specify an alternate forms file with <b>-form</b> <i>formfile</i>.</p>
<p>The “<i>rcvdistcomps</i>” file uses the format string facility described in <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5). In addition to the standard format escapes, <b>rcvdist</b> also recognizes the following <i>component</i> escape:</p>
 <pre><i>Escape	Returns	Description</i>
addresses	string	the addresses to distribute to</pre> <p>By default, <b>rcvdist</b> uses the <b>post</b> program to deliver the message, although this can be changed by defining the <i>postproc</i> profile component.</p> <h2>FILES</h2>
<pre>^/etc/nmh/rcvdistcomps~^Default message skeleton
^or &lt;mh-dir&gt;/rcvdistcomps~^User's message skeleton
^/etc/nmh/mts.conf~^nmh mts configuration file
^/etc/nmh/maildelivery~^Default delivery file
^$HOME/.maildelivery~^User's delivery file</pre> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-rcvpack/">rcvpack</a></i>(1), <i><a href="/docs/linux/man/1-rcvstore/">rcvstore</a></i>(1), <i><a href="/docs/linux/man/1-rcvtty/">rcvtty</a></i>(1), <i><a href="/docs/linux/man/1-slocal/">slocal</a></i>(1), <i><a href="/docs/linux/man/5-mh-format/">mh-format</a></i>(5)</p>
