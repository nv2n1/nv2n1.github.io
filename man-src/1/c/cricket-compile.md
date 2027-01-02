---
title: "cricket-compile(1)"
name: "cricket-compile"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cricket-compile/"
description: "cricket – A program to manage the collection and display of time-series data"
---

<p>cricket – A program to manage the collection and display of time-series data</p> <h2>SYNOPSIS</h2>
<pre><code>cricket-compile
/usr/share/cricket/collector
/usr/lib/cgi-bin/cricket/grapher.cgi</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the programs associated with Cricket.</p>
<dl> 
<dt><b>cricket-compile</b></dt> 
<dd>The <b>cricket-compile</b> program compiles the Cricket config tree (found in <i>/etc/cricket</i>) into the format read by the collector. It is normally run after editing the files in the config tree. No options are needed.</dd> 
<dt><b>collector</b></dt> 
<dd>The <b>collector</b> program reads a Cricket configuration from <i>/etc/cricket</i>, compiled by the <b>cricket-compile</b> command, and collects and stores data according to the information found there. It is normally run periodically from a <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8) job.</dd> 
<dt><b>grapher.cgi</b></dt> 
<dd><b>grapher.cgi</b> is a CGI program to display the data collected by Cricket in a graphical format. It is usually accessed using a web browser, e.g. using the URL http://localhost/cgi-bin/cricket/grapher.cgi. It will allow you to navigate around all of the targets in the config tree.</dd>
</dl>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page. Instead, it has documentation in the HTML format; see below.</p> <h2>SEE ALSO</h2>
<p>The programs are documented fully by various HTML documents available via the help system, or directly in /usr/share/doc/cricket. <br/> dhelp(1), <a href="/docs/linux/man/1-dwww/">dwww</a>(1), <a href="/docs/linux/man/8-cron/">cron</a>(8)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Matt Zimmerman &lt;mdz@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
