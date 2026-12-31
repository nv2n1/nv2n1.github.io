---
title: "monitorix(8)"
name: "monitorix"
section: "8"
letter: "m"
url: "/docs/linux/man/8-monitorix/"
description: "monitorix – a lightweight system monitoring tool"
---

<p>monitorix – a lightweight system monitoring tool</p> <h2>SYNOPSIS</h2>
<pre><code>monitorix -c configfile [-p pidfile] [-d none | graph[,graph] | all] [-v] [-n] [-u] [-s splitpolicy] [-e report=&lt;timeframe&gt;,graphs=&lt;graph&gt;[+graph][+graph...],to=&lt;email&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This Perl daemon starts the main Monitorix process, which gathers statistics about the system it is running on and stores this information in a set of RRD files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>configfile</i></dt> 
<dd>The default location of the main configuration file varies depending on the operating system:</dd>
</dl>

<p>Linux: <i>/etc/monitorix/monitorix.conf</i>
<br/>
FreeBSD: <i>/usr/local/etc/monitorix.conf</i></p><p>Extra configuration files can be placed in <i>/etc/monitorix/conf.d</i>, they will be loaded right after the main configuration file (overriding previous options).</p> <dl> 
<dt><b>-p</b> <i>pidfile</i></dt> 
<dd>Stores the daemon's process ID into the specified file.</dd> 
<dt><b>-d</b> none | graph[,graph] | all</dt> 
<dd>Logs more information about what <b>monitorix</b> is doing internally. The keys reflect if the data collected must be displayed on each case. If <b>all</b> is defined, the data collected of all enabled graphs will be shown. If <b>none</b> is defined no data collected will be shown. Finally it is also possible to define a comma-separated list of graph names from which show their data collected. <br/> For a reference of all graph names check the option <b>graph_name</b> in the <i>monitorix.conf</i> configuration file.</dd> 
<dt><b>-v</b></dt> 
<dd>Displays version information.</dd> 
<dt><b>-n</b></dt> 
<dd>This argument will prevent Monitorix from daemonizing, and hence, forcing it to run in foreground. This is specially useful for debugging purposes.</dd> 
<dt><b>-u</b></dt> 
<dd>This option will force Monitorix to run under the regular user who started it. It's necessary to make sure that this user will have write permissions to the directory and files pointed by the options <b>base_dir</b>, <b>base_lib</b> and <b>log_file</b> (either for <i>monitorix</i> and for the HTTP built-in server). Also, you must know that some graphs might not work because only the 'root' user is capable to get such statistics. Check the log files after starting Monitorix in this mode.</dd> 
<dt><b>-s</b> <i>splitpolicy</i></dt> 
<dd>This option decides which part of a line in the config file will be the key and which one will be the value. The split policy accepts the values <i>guess</i> (which is the default), <i>whitespace</i> (which causes the Monitorix to split by whitespace) and <i>equalsign</i> (which causes it to split strictly by equal sign).</dd> 
<dt><b>-e</b> report=<i>timeframe</i>,graphs=<i>graph</i>[<i>+graph</i>][<i>+graph</i>...],to=<i>email</i></dt> 
<dd>This option permits one to send email reports unscheduled (i.e: at any time). You don't need to stop your current Monitorix instance, just execute a new one with the new parameter -e and once the job is done it will terminate itself, without affecting your current Monitorix instance. The following is an example of how to send an email report that includes the last day of <i>system</i>, <i>kernel</i> and <i>hptemp</i> graphs to the <i>user@example.com</i> email address:</dd>
</dl>

<p># monitorix -c &lt;/etc/monitorix/conf.d/local.conf&gt; -e report=daily,graphs=system+kern+hptemp,to=user@example.com</p><p>This option requires to have previously enabled the <i>emailreports</i> module.</p> <h2>SIGNALS</h2>
<p>On receipt of a SIGHUP, <b>monitorix</b> will close and reopen its log file (provided that it has a filename defined). This is useful in scripts which rotate and age log files.</p>
<p>Note that the configuration file is not re-read.</p> <h2>FILES</h2>
<p>The following set of the files are created on every startup:</p>
<dl> 
<dt><b>&lt;base_dir&gt;/cgi/monitorix.conf.path</b></dt> 
<dd>Stores the path of <i>configfile</i> and other information.</dd> 
<dt><b>&lt;base_dir&gt;/cgi/monitorix.hplog</b></dt> 
<dd>Stores the output of <i>hplog</i> command.</dd> 
<dt><b>&lt;base_dir&gt;/index.html</b></dt> 
<dd>HTML main page.</dd>
</dl> <h2>AUTHOR</h2>
<p>Monitorix is written by Jordi Sanfeliu &lt;jordi@fibranet.cat&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2005-2024 Jordi Sanfeliu <br/> Licensed under the GNU General Public License version 2 (GPLv2).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-monitorix-conf/">monitorix.conf</a></b>(5)</p>
