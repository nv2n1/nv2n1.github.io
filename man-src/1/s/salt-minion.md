---

title: "salt-minion(1)"
name: "salt-minion"
section: "1"
letter: "s"
url: "/docs/linux/man/1-salt-minion/"
description: "salt-minion – salt-minion Documentation"
---

<p> salt-minion &#8211; salt-minion Documentation </p>
<p> The Salt minion daemon, receives commands from a remote Salt master.</p>
<h2>SYNOPSIS</h2>
<pre>
salt-minion [ options ]
</pre>
<h2>DESCRIPTION</h2>
<p> The Salt minion receives commands from the central Salt master and replies with the results of said commands.</p>
<h2>OPTIONS</h2>
<dl>
<dt><code>--version</code></dt>
<dd> Print the version of Salt that is running.</dd>
<dt><code>--versions-report</code></dt>
<dd> Show program&#8217;s dependencies and version number, and then exit</dd>
<dt><code>-h, --help</code></dt>
<dd> Show the help message and exit</dd>
<dt><code>-c CONFIG_DIR, --config-dir=CONFIG_dir</code></dt>
<dd> The location of the Salt configuration directory. This directory contains the configuration files for Salt master and minions. The default location on most systems is <code>/etc/salt</code>.</dd>
<dt><code>-u USER, --user=USER</code></dt>
<dd> Specify user to run salt-minion</dd>
<dt><code>-d, --daemon</code></dt>
<dd> Run salt-minion as a daemon</dd>
<dt><code>--pid-file PIDFILE</code></dt>
<dd> Specify the location of the pidfile. Default: /var/run/salt-minion.pid</dd></dl>
<h3>Logging Options</h3>
<p> Logging options which override any settings defined on the configuration files.</p>
<dl>
<dt><code>-l LOG_LEVEL, --log-level=LOG_LEVEL</code></dt>
<dd> Console logging log level. One of <code>all</code>, <code>garbage</code>, <code>trace</code>, <code>debug</code>, <code>info</code>, <code>warning</code>, <code>error</code>, <code>quiet</code>. Default: <code>warning</code>.</dd>
<dt><code>--log-file=LOG_FILE</code></dt>
<dd> Log file path. Default: /var/log/salt/minion.</dd>
<dt><code>--log-file-level=LOG_LEVEL_LOGFILE</code></dt>
<dd> Logfile logging log level. One of <code>all</code>, <code>garbage</code>, <code>trace</code>, <code>debug</code>, <code>info</code>, <code>warning</code>, <code>error</code>, <code>quiet</code>. Default: <code>warning</code>.</dd></dl>
<h2>SEE ALSO</h2>
<p> <i>salt(1)</i> <i><a href="/docs/linux/man/7-salt/">salt</a>(7)</i> <i><a href="/docs/linux/man/1-salt-master/">salt-master</a>(1)</i></p>
<h2>AUTHOR</h2>
<p> Thomas S. Hatch &lt;thatch45 [at] gmail.com&gt; and many others, please see the Authors file</p>
<h2>COPYRIGHT</h2>
<p> 2016 SaltStack, Inc. </p>
