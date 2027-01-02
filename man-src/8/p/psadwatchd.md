---
title: "psadwatchd(8)"
name: "psadwatchd"
section: "8"
letter: "p"
url: "/docs/linux/man/8-psadwatchd/"
description: "psadwatchd – checks to make sure kmsgsd and psad are running."
---

<p><b>psadwatchd</b> - checks to make sure kmsgsd and psad are running.</p> <h2>SYNOPSIS</h2>
<pre><code>psadwatchd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>psadwatchd</b> checks on an interval of every five seconds to make sure that kmsgsd and psad are running on the box. If either of the other two daemons have died, psadwatchd will restart the daemon and notify each email address listed in the EMAIL_ADDRESSES variable (see /etc/psad/psad.conf) that the daemon has been restarted. <b>psadwatchd</b> uses the psad.conf configuration file which by default is located at /etc/psad/psad.conf, but a different path can be specified on the command line.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c &lt;config-file&gt;</b></dt> 
<dd>Specify path to config file instead of using the default configuration file /etc/psad/psad.conf.</dd> 
<dt><b>-D</b></dt> 
<dd>Dump the configuration values that <b>psadwatchd</b> derives from /etc/psad/psad.conf (or other override files) on STDERR.</dd> 
<dt><b>-h</b></dt> 
<dd>Display usage information and exit.</dd> 
<dt><b>-O &lt;config-file&gt;</b></dt> 
<dd>Override config variable values that are normally read from the /etc/psad/psad.conf file with values from the specified file. Multiple override config files can be given as a comma separated list.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>psad</b>(8), <b>kmsgsd</b>(8),</p> <h2>AUTHOR</h2>
<p>Michael Rash (mbr@cipherdyne.org)</p>
<p>This manual page was written by Daniel Gubser &lt;daniel.gubser@gutreu.ch&gt; for the Debian GNU/Linux system (but may be used by others).</p> <h2>DISTRIBUTION</h2>
<p><b>psad</b> is distributed under the GNU General Public License (GPL), and the latest version may be downloaded from <b>http://www.cipherdyne.org</b></p>
