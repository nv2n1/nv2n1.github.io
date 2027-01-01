---
title: "initctl(8)"
name: "initctl"
section: "8"
letter: "i"
url: "/docs/linux/man/8-initctl/"
description: "initctl – Control tool for Finit"
---

<p><code>initctl</code> – Control tool for Finit</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>/sbin/initctl</code></td> <td>[<code>-bcfhjlpqtvV</code>] [COMMAND]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>initctl</code> is the official tool for interacting with finit(8). It comes with functions for showing status, querying health of services, as well as editing, enabling and disabling services.</p> <h2>OPTIONS</h2>
<p>This program follows the usual UNIX command line syntax, with long options starting with two dashes (`-'). The options are as follows:</p>
<dl> 
<dt><code>-b,</code> <code>--batch</code></dt> 
<dd>Batch mode, no screen size probing. Useful for scripting</dd> 
<dt><code>-c,</code> <code>--create</code></dt> 
<dd>Create missing paths (and files) as needed. Useful with the <code>edit</code> command</dd> 
<dt><code>-f,</code> <code>--force</code></dt> 
<dd>Ignore missing files and arguments, never prompt</dd> 
<dt><code>-h,</code> <code>--help</code></dt> 
<dd>Show built-in help text</dd> 
<dt><code>-j,</code> <code>--json</code></dt> 
<dd>JSON output in <var>status</var> and <var>cond</var> commands</dd> 
<dt><code>-n,</code> <code>--noerr</code></dt> 
<dd>When scripting <code>initctl</code> to stop, start, restart, or signal a task or service, this option can be used to ignore error 69 (no such task or service) and instead return 0 (OK)</dd> 
<dt><code>-1,</code> <code>--once</code></dt> 
<dd>Only one lap in commands like top</dd> 
<dt><code>-p,</code> <code>--plain</code></dt> 
<dd>Use plain table headings, no ANSI control characters</dd> 
<dt><code>-q,</code> <code>--quiet</code></dt> 
<dd>Silent, only return status of command</dd> 
<dt><code>-t,</code> <code>--no-heading</code></dt> 
<dd>Skip table headings</dd> 
<dt><code>-v,</code> <code>--verbose</code></dt> 
<dd>Verbose output, where applicable</dd> 
<dt><code>-V,</code> <code>--version</code></dt> 
<dd>Show program version</dd>
</dl> <h2>COMMANDS</h2>
<dl> 
<dt><code>initctl</code> <var>debug</var></dt> 
<dd>Toggle <code>finit</code> (daemon) debug to /dev/console</dd> 
<dt><code>initctl</code> <var>help</var></dt> 
<dd>Show built-in help text</dd> 
<dt><code>initctl</code> <var>version</var></dt> 
<dd>Show program version</dd> 
<dt><code>initctl</code> <var>ls</var> | <var>list</var></dt> 
<dd>List all <code>*.conf</code> files in /etc/finit.d</dd> 
<dt><code>initctl</code> <var>create</var> <var>CONF</var></dt> 
<dd>Create <code>.conf</code> in /etc/finit.d/available. <p>Piping the contents into <code>initctl</code> works as one would expect:</p> <pre>echo &quot;task name:foo /tmp/foo.sh -- Foo logger&quot; | initctl create foo
initctl enable foo
initctl reload</pre> </dd> 
<dt><code>initctl</code> <var>delete</var> <var>CONF</var></dt> 
<dd>Delete <code>.conf</code> in /etc/finit.d/available</dd> 
<dt><code>initctl</code> <var>show</var> <var>CONF</var></dt> 
<dd>Show <code>.conf</code> in /etc/finit.d/available</dd> 
<dt><code>initctl</code> <var>edit</var> <var>CONF</var></dt> 
<dd>Edit <code>.conf</code> in /etc/finit.d/available</dd> 
<dt><code>initctl</code> <var>touch</var> <var>CONF</var></dt> 
<dd>Change (mark as modified) <code>.conf</code> in /etc/finit.d/available, like <var>edit</var> this tells <code>finit</code> that a configuration has been changed and is a candidate to be reloaded (SIGHUP'ed or restarted) on <code>initctl reload</code> in dependency order</dd> 
<dt><code>initctl</code> <var>enable</var> <var>CONF</var></dt> 
<dd>Enable <code>.conf</code> in /etc/finit.d/available, i.e., add symlink in /etc/finit.d/enabled</dd> 
<dt><code>initctl</code> <var>disable</var> <var>CONF</var></dt> 
<dd>Disable <code>.conf</code> in /etc/finit.d/enabled, i.e., removes symlink</dd> 
<dt><code>initctl</code> <var>reload</var></dt> 
<dd>Reload all (touched) <code>*.conf in</code> /etc/finit.d and activate changes</dd> 
<dt><code>initctl</code> <var>cond set</var> <var>COND</var> [COND ...]</dt> 
<dd>Set (assert) user-defined condition, <code>+usr/COND</code></dd> 
<dt><code>initctl</code> <var>cond get</var> <var>COND</var></dt> 
<dd>Get (quietly) the status of any condition. Defaults to user-defined condions, but if a slash is detected, e.g., <code>pid/foo</code> or <code>net/eth0/exist</code>, then any condition can be read. <p>The command is geared for scripting, check the exit code to get the status of the condition: 0 - on, 1 - off, 255 - flux. For a more verbose output, use the <code>-v</code> option</p> </dd> 
<dt><code>initctl</code> <var>cond clr</var> | <var>clear</var> <var>COND</var> [COND ...]</dt> 
<dd>Clear (deassert) user-defined condition, <code>-usr/COND</code></dd> 
<dt><code>initctl</code> <var>cond status</var></dt> 
<dd>Show condition status, default <code>cond</code> command. Also supports the <code>-j</code> option for detailed JSON output</dd> 
<dt><code>initctl</code> <var>cond dump</var> [<code>TYPE</code>]</dt> 
<dd>Dump all, or a given type of, conditions and their status. Also supports the <code>-j</code> option for detailed JSON output</dd> 
<dt><code>initctl</code> <var>ident</var> [<code>NAME</code>]</dt> 
<dd>Display indentities of all run/task/services, or only instances matching <code>NAME</code>. A partial string, e.g., <code>NAM</code>, will not match anything</dd> 
<dt><code>initctl</code> <var>log</var> [<code>NAME</code>]</dt> 
<dd>Show ten last Finit, or <code>NAME</code>, messages from syslog</dd> 
<dt><code>initctl</code> <var>start</var> <code>NAME[:ID]</code></dt> 
<dd>Start service by name, with optional ID, e.g., <code>initctl start tty:1</code></dd> 
<dt><code>initctl</code> <var>stop</var> <code>NAME[:ID]</code></dt> 
<dd>Stop/Pause a running service by name</dd> 
<dt><code>initctl</code> <var>reload</var> <code>NAME[:ID]</code></dt> 
<dd>Reload service as if its configuration had changed. Internally, <code>finit</code> marks the named service as &quot;dirty&quot; and turns the state machine, resulting in a SIGHUP or restart of (at least) the named service. Any dependant services are also restarted. <p><b>Note:</b> no .conf file is reloaded with this variant of the command. Essentially it is the same as calling <code>restart</code>. Except for two things:</p> <ol> <li>if the service supports HUP (or has a <code>reload:script</code>) it is signaled instead of stop-started, and</li> <li>it allows restarting run/task in the same runlevel -- which is otherwise restricted</li> </ol> </dd> 
<dt><code>initctl</code> <var>&lt;kill</var> | <var>signal&gt;</var> <code>NAME:[ID] S</code></dt> 
<dd>Send signal S to service, by name. <code>S</code> may be a complete signal name such as SIGHUP, or short name such as HUP, or the signal number such as 1 (SIGHUP)</dd> 
<dt><code>initctl</code> <var>restart</var> <code>NAME[:ID]</code></dt> 
<dd>Restart (stop/start) service by name</dd> 
<dt><code>initctl</code> <var>status</var> <code>NAME[:ID]</code></dt> 
<dd>Show service status, by name. If only <code>NAME</code> is given and multiple instances exits, a summary of all matching instances are shown. Only an exact match displays detailed status for a given instance. <p>With the <code>-q</code> option this command is silent, provided the <var>NAME[:ID]</var> selection matches a single run/task/service. The exit code of <code>initctl</code> is non-zero if there is a problem. Zero is returned if a run/task has run (at least) once in the current runlevel, and when a service is running (as expected). See the <code>-j</code> option for detailed JSON output suitable for machine parsing.</p> <p><b>Tip:</b> <a href="/docs/linux/man/1-jq/">jq</a>(1) is a useful scripting tool in combination with JSON output</p> </dd> 
<dt><code>initctl</code> <var>status</var></dt> 
<dd>Show status of all services, default command. Also supports the <code>-j</code> option for detailed JSON output</dd> 
<dt><code>initctl</code> <var>cgroup</var></dt> 
<dd>List cgroup config overview</dd> 
<dt><code>initctl</code> <var>ps</var></dt> 
<dd>List processes based on cgroups</dd> 
<dt><code>initctl</code> <var>top</var></dt> 
<dd>Show top-like listing based on cgroups</dd> 
<dt><code>initctl</code> <var>plugins</var></dt> 
<dd>List installed plugins</dd> 
<dt><code>initctl</code> <var>runlevel</var> [<var>0-9</var>]</dt> 
<dd>Show or set runlevel: 0 halt, 6 reboot. <p>If called at boot (runlevel S) to set the runlevel, Finit only schedules the change, effectively overriding the configured runlevel from /etc/finit.conf. Useful to trigger a fail-safe mode, or similar</p> </dd> 
<dt><code>initctl</code> <var>reboot</var></dt> 
<dd>Reboot system, default if <code>reboot</code> is symlinked to <code>initctl</code></dd> 
<dt><code>initctl</code> <var>halt</var></dt> 
<dd>Halt system, default if <code>halt</code> is symlinked to <code>initctl</code></dd> 
<dt><code>initctl</code> <var>poweroff</var></dt> 
<dd>Power-off system, default if <code>poweroff</code> is symlinked to <code>initctl</code></dd> 
<dt><code>initctl</code> <var>suspend</var></dt> 
<dd>Suspend system, default if <code>suspend</code> is symlinked to <code>initctl</code></dd> 
<dt><code>initctl</code> <var>utmp show</var></dt> 
<dd>Raw dump of UTMP/WTMP db</dd>
</dl> <h2>SEE ALSO</h2>
<p>finit.conf(5) finit(8)</p> <h2>AUTHORS</h2>
<p><code>finit</code> was conceived and reverse engineered by Claudio Matsuoka. Since v1.0, maintained by Joachim Wiberg, with contributions by many others.</p>
