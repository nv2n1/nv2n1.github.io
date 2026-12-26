---

title: "lxc-console(1)"
name: "lxc-console"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lxc-console/"
description: "lxc-console – Launch a console for the specified container"
---

<p>lxc-console – Launch a console for the specified container</p> <h2>SYNOPSIS</h2>
<pre><code>lxc-console
{-n name} [-e escape character] [-t ttynum]</code></pre><h2>DESCRIPTION</h2>
<p>If the tty service has been configured and is available for the container specified as parameter, this command will launch a console allowing to log on the container.</p>
<p>The available tty are free slots taken by this command. That means if the container has four ttys available and the command has been launched four times each taking a different tty, the fifth command will fail because no console will be available.</p>
<p>The command will connect to a tty. If the connection is lost or broken, the command can be launched again and regain the tty at the state it was before the disconnection.</p>
<p>A <i>ttynum</i> of 0 may be given to attach to the container's /dev/console instead of its dev/tty&lt;<i>ttynum</i>&gt;.</p>
<p>A keyboard escape sequence may be used to disconnect from the tty and quit lxc-console. The default escape sequence is &lt;Ctrl+a q&gt;.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-e, --escape </b><i>escape character</i></dt> 
<dd>Specify the escape sequence prefix to use instead of &lt;Ctrl a&gt;. This may be given as '^letter' or just 'letter'. For example to use &lt;Ctrl+b q&gt; as the escape sequence use -e '^b'.</dd> 
<dt><b>-t, --tty </b><i>ttynum</i></dt> 
<dd>Specify the tty number to connect to or 0 for the console. If not specified the next available tty number will be automatically chosen by the container.</dd>
</dl> <h2>COMMON OPTIONS</h2>
<p>These options are common to most of lxc commands.</p>
<dl> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print a longer usage message than normal.</dd> 
<dt><b>--usage</b></dt> 
<dd>Give the usage message</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>mute on</dd> 
<dt><b>-P, --lxcpath=</b><i>PATH</i></dt> 
<dd>Use an alternate container path. The default is /var/lib/lxc.</dd> 
<dt><b>-o, --logfile=</b><i>FILE</i></dt> 
<dd>Output to an alternate log <i>FILE</i>. The default is no log.</dd> 
<dt><b>-l, --logpriority=</b><i>LEVEL</i></dt> 
<dd>Set log priority to <i>LEVEL</i>. The default log priority is ERROR. Possible values are : FATAL, ALERT, CRIT, WARN, ERROR, NOTICE, INFO, DEBUG, TRACE. <p>Note that this option is setting the priority of the events log in the alternate log file. It do not have effect on the ERROR events log on stderr.</p> </dd> 
<dt><b>-n, --name=</b><i>NAME</i></dt> 
<dd>Use container identifier <i>NAME</i>. The container identifier format is an alphanumeric string.</dd> 
<dt><b>--rcfile=</b><i>FILE</i></dt> 
<dd>Specify the configuration file to configure the virtualization and isolation functionalities for the container. <p>This configuration file if present will be used even if there is already a configuration file present in the previously created container (via lxc-create).</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Show the version number.</dd>
</dl> <h2>DIAGNOSTIC</h2>
<dl> 
<dt>tty service denied</dt> 
<dd>No tty is available or there is not enough privilege to use the console. For example, the container belongs to user &quot;foo&quot; and &quot;bar&quot; is trying to open a console to it.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-lxc/">lxc</a></b>(7), <b><a href="/docs/linux/man/1-lxc-create/">lxc-create</a></b>(1), <b>lxc-copy</b>(1), <b><a href="/docs/linux/man/1-lxc-destroy/">lxc-destroy</a></b>(1), <b><a href="/docs/linux/man/1-lxc-start/">lxc-start</a></b>(1), <b><a href="/docs/linux/man/1-lxc-stop/">lxc-stop</a></b>(1), <b><a href="/docs/linux/man/1-lxc-execute/">lxc-execute</a></b>(1), <b><a href="/docs/linux/man/1-lxc-console/">lxc-console</a></b>(1), <b><a href="/docs/linux/man/1-lxc-monitor/">lxc-monitor</a></b>(1), <b><a href="/docs/linux/man/1-lxc-wait/">lxc-wait</a></b>(1), <b><a href="/docs/linux/man/1-lxc-cgroup/">lxc-cgroup</a></b>(1), <b><a href="/docs/linux/man/1-lxc-ls/">lxc-ls</a></b>(1), <b><a href="/docs/linux/man/1-lxc-info/">lxc-info</a></b>(1), <b><a href="/docs/linux/man/1-lxc-freeze/">lxc-freeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-unfreeze/">lxc-unfreeze</a></b>(1), <b><a href="/docs/linux/man/1-lxc-attach/">lxc-attach</a></b>(1), <b><a href="/docs/linux/man/5-lxc-conf/">lxc.conf</a></b>(5)</p>
