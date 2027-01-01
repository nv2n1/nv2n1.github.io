---
title: "cyrus-makedirs(8)"
name: "cyrus-makedirs"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cyrus-makedirs/"
description: "cyrus-makedirs – Sets up the Cyrus IMAPd system directories (spools)"
---

<p>cyrus-makedirs – Sets up the Cyrus IMAPd system directories (spools)</p> <h2>SYNOPSIS</h2>
<pre><code>cyrus-makedirs [configfile]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cyrus-makedirs</b> command. Cyrus-makedirs is the Debian version of Cyrus upstream's mkimap program.</p>
<p>You <b>should</b> call /usr/sbin/cyrus makedirs when you change any <a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5) options that create or rename Cyrus mail stores/spools/partitions. It will be called automatically on package upgrades.</p> <h2>OPTIONS</h2>
<p>You can optionally tell cyrus-makedirs the Cyrus imapd.conf config file to use. /etc/imapd.conf is assumed, if no parameters are given.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-imapd-conf/">imapd.conf</a>(5),</b> <b>/etc/default/cyrus-imapd</b></p> <h2>AUTHOR</h2>
<p>This manual page was written by Henrique de Moraes Holschuh &lt;hmh@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
