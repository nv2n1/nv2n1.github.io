---
title: "doas(1)"
name: "doas"
section: "1"
letter: "d"
url: "/docs/linux/man/1-doas/"
description: "doas – execute commands as another user"
---

<p><code>doas</code> – execute commands as another user</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>doas</code></td> <td>[<code>-Lns</code>] [<code>-C</code> <var>config</var>] [<code>-u</code> <var>user</var>] <var>command</var> [<var>args</var>]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>doas</code> utility executes the given command as another user. The <var>command</var> argument is mandatory unless <code>-C</code>, <code>-L</code>, or <code>-s</code> is specified.</p>
<p>The user will be required to authenticate by entering their password, unless configured otherwise.</p>
<p>By default, a new environment is created. The variables <code>HOME</code>, <code>LOGNAME</code>, <code>PATH</code>, <code>SHELL</code>, and <code>USER</code> and the <a href="/docs/linux/man/2-umask/">umask</a>(2) are set to values appropriate for the target user. <code>DOAS_USER</code> is set to the name of the user executing <code>doas</code>. The variables <code>DISPLAY</code> and <code>TERM</code> are inherited from the current environment. This behavior may be modified by the config file. The working directory is not changed.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-C</code> <var>config</var></dt> 
<dd>Parse and check the configuration file <var>config</var>, then exit. If <var>command</var> is supplied, <code>doas</code> will also perform command matching. In the latter case either ‘permit’, ‘permit nopass’ or ‘deny’ will be printed on standard output, depending on command matching results. No command is executed.</dd> 
<dt><code>-L</code></dt> 
<dd>Clear any persisted authentications from previous invocations, then immediately exit. No command is executed.</dd> 
<dt><code>-n</code></dt> 
<dd>Non interactive mode, fail if the matching rule doesn't have the <code>nopass</code> option.</dd> 
<dt><code>-s</code></dt> 
<dd>Execute the shell from <code>SHELL</code> or /etc/passwd.</dd> 
<dt><code>-u</code> <var>user</var></dt> 
<dd>Execute the command as <var>user</var>. The default is root.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>doas</code> utility exits 0 on success, and &gt;0 if an error occurs. It may fail for one of the following reasons:</p>

<ul> <li>The config file /etc/doas.conf could not be parsed.</li> <li>The user attempted to run a command which is not permitted.</li> <li>The password was incorrect.</li> <li>The specified command was not found or is not executable.</li>
</ul> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-su/">su</a>(1), doas.conf(5)</p> <h2>HISTORY</h2>
<p>The <code>doas</code> command first appeared in OpenBSD 5.8.</p> <h2>AUTHORS</h2>
<p>Ted Unangst &lt;<a href="mailto:tedu@openbsd.org">tedu@openbsd.org</a>&gt;</p>
