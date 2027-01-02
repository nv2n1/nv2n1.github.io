---
title: "kmsgsd(8)"
name: "kmsgsd"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kmsgsd/"
description: "kmsgsd – separates iptables messages from all other kernel messages."
---

<p><b>kmsgsd</b> - separates iptables messages from all other kernel messages.</p> <h2>SYNOPSIS</h2>
<pre><code>kmsgsd</code></pre><h2>DESCRIPTION</h2>
<p><b>kmsgsd</b> reads messages from the /var/lib/psad/psadfifo named pipe and prints any firewall related log messages to the psad data file &quot;/var/log/psad/fwdata&quot;. <b>psad</b> cannot detect port scans or other suspect traffic without kmsgsd running on the machine. <b>kmsgsd</b> uses the psad.conf configuration file which by default is located at /etc/psad/psad.conf, but a different path can be specified on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c &lt;config-file&gt;</b></dt> 
<dd>Specify path to config file instead of using the default configuration file /etc/psad/psad.conf.</dd> 
<dt><b>-D</b></dt> 
<dd>Dump the configuration values that <b>kmsgd</b> derives from /etc/psad/psad.conf (or other override files) on STDERR.</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-O &lt;config-file&gt;</b></dt> 
<dd>Override config variable values that are normally read from the /etc/psad/psad.conf file with values from the specified file. Multiple override config files can be given as a comma separated list.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>psad</b>(8), <b>psadwatchd</b>(8),</p> <h2>AUTHOR</h2>
<p>Michael Rash (mbr@cipherdyne.org)</p>
<p>This manual page was written by Daniel Gubser &lt;daniel.gubser@gutreu.ch&gt; for the Debian GNU/Linux system (but may be used by others).</p> <h2>DISTRIBUTION</h2>
<p><b>psad</b> is distributed under the GNU General Public License (GPL), and the latest version may be downloaded from <b>http://www.cipherdyne.org</b></p>
