---

title: "collectd(1)"
name: "collectd"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collectd/"
description: "collectd – System statistics collection daemon"
---

<p>collectd – System statistics collection daemon</p> <h2>SYNOPSIS</h2>
<pre><code>collectd [options]</code></pre><h2>DESCRIPTION</h2>
<p>collectd is a daemon that receives system statistics and makes them available in a number of ways. The main daemon itself doesn't have any real functionality apart from loading, querying and submitting to plugins. For a description of available plugins please see &quot;PLUGINS&quot; below.</p> <h2>OPTIONS</h2>
<p>Most of collectd's configuration is done using using a configfile. See <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for an in-depth description of all options.</p>
<dl> 
<dt><b>-C</b> <i>&lt;config-file&gt;</i></dt> 
<dd>Specify an alternative config file. This is the place to go when you wish to change <b>collectd</b>'s behavior. The path may be relative to the current working directory.</dd> 
<dt><b>-t</b></dt> 
<dd>Test the configuration only. The program immediately exits after parsing the config file. A return code not equal to zero indicates an error.</dd> 
<dt><b>-T</b></dt> 
<dd>Test the plugin read callbacks only. The program immediately exits after invoking the read callbacks once. A return code not equal to zero indicates an error.</dd> 
<dt><b>-P</b> <i>&lt;pid-file&gt;</i></dt> 
<dd>Specify an alternative pid file. This overwrites any settings in the config file. This is thought for init-scripts that require the PID-file in a certain directory to work correctly. For everyday-usage use the <b>PIDFile</b> config-option.</dd> 
<dt><b>-B</b></dt> 
<dd>If set, collectd will <i>not</i> try to create its base directory. If the base directory does not exist, it will exit rather than trying to create the directory.</dd> 
<dt><b>-f</b></dt> 
<dd>Don't fork to the background. <i>collectd</i> will also <b>not</b> close standard file descriptors, detach from the session nor write a pid file. This is mainly thought for 'supervising' init replacements such as <i>runit</i>. If using <i>upstart</i> or <i>systemd</i> though, starting with version 5.5.0 <i>collectd</i> is able to notify these two init replacements, and <b>does</b> require forking to the background for process supervision. The <i>contrib/</i> directory has sample <i>upstart</i> and <i>systemd</i> configuration files.</dd> 
<dt><b>-h</b></dt> 
<dd>Output usage information and exit.</dd>
</dl> <h2>PLUGINS</h2>
<p>As noted above, the real power of collectd lies within its plugins. A (hopefully complete) list of plugins and short descriptions can be found in the <i>README</i> file that is distributed with the sourcecode. If you're using a package it's a good bet to search somewhere near <i>/usr/share/doc/collectd</i>.</p>
<p>There are two big groups of plugins, <b>input</b> and <b>output</b> plugins:</p>
<ul> <li>Input plugins are queried periodically. They somehow acquire the current value of whatever they where designed to work with and submit these values back to the daemon, i. e. they &quot;dispatch&quot; the values. As an example, the &quot;cpu plugin&quot; reads the current cpu-counters of time spent in the various modes (user, system, nice, ...) and dispatches these counters to the daemon.</li> <li>Output plugins get the dispatched values from the daemon and does something with them. Common applications are writing to RRD-files, CSV-files or sending the data over a network link to a remote box.</li>
</ul>
<p>Of course not all plugins fit neatly into one of the two above categories. The &quot;network plugin&quot;, for example, is able to send (i. e. &quot;write&quot;) <b>and</b> receive (i. e. &quot;dispatch&quot;) values. Also, it opens a socket upon initialization and dispatches the values when it receives them and isn't triggered at the same time the input plugins are being read. You can think of the network receive part as working asynchronous if it helps.</p>
<p>In addition to the above, there are &quot;logging plugins&quot;. Right now those are the &quot;logfile plugin&quot; and the &quot;syslog plugin&quot;. With these plugins collectd can provide information about issues and significant situations to the user. Several loglevels let you suppress uninteresting messages.</p>
<p>Starting with version 4.3.0 collectd has support for <b>monitoring</b>. This is done by checking thresholds defined by the user. If a value is out of range, a notification will be dispatched to &quot;notification plugins&quot;. See <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5) for more detailed information about threshold checking.</p>
<p>Please note that some plugins, that provide other means of communicating with the daemon, have manpages of their own to describe their functionality in more detail. In particular those are <b><a href="/docs/linux/man/5-collectd-email/">collectd-email</a></b>(5), <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5), <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5), <b><a href="/docs/linux/man/5-collectd-snmp/">collectd-snmp</a></b>(5), and <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5)</p> <h2>SIGNALS</h2>
<p><b>collectd</b> accepts the following signals:</p>
<dl> 
<dt><b>SIGINT</b>, <b>SIGTERM</b></dt> 
<dd>These signals cause <b>collectd</b> to shut down all plugins and terminate.</dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>This signal causes <b>collectd</b> to signal all plugins to flush data from internal caches. E. g. the &quot;rrdtool plugin&quot; will write all pending data to the RRD files. This is the same as using the &quot;FLUSH -1&quot; command of the &quot;unixsock plugin&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-email/">collectd-email</a></b>(5), <b><a href="/docs/linux/man/5-collectd-exec/">collectd-exec</a></b>(5), <b><a href="/docs/linux/man/5-collectd-perl/">collectd-perl</a></b>(5), <b><a href="/docs/linux/man/5-collectd-snmp/">collectd-snmp</a></b>(5), <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5), <b><a href="/docs/linux/man/5-types-db/">types.db</a></b>(5), &lt;http://collectd.org/&gt;</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo@collectd.org&gt;</p>
