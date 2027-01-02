---
title: "slack.conf(5)"
name: "slack-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-slack-conf/"
description: "slack.conf – configuration file for slack"
---

<p>slack.conf – configuration file for slack</p>
 <h2>DESCRIPTION</h2>
<p>The file <i>/etc/slack.conf</i> contains configuration information for <b>slack</b>(8) and its backends. It should contain one keyword-value pair per line, separated by an '=' sign. Keywords must consist solely of capital letters and underscores. Values may take any appropriate format, but must not begin with a space. Comments start with '#', and all text from the '#' to the end of a line is ignored. Trailing whitespace on lines is ignored. Empty lines or lines consisting of only whitespace and comments are ignored.</p>
<p>Valid keywords are:</p>
<dl> 
<dt><b>SOURCE</b></dt> 
<dd>The master source for slack roles. It can be in one of four forms:</dd>
</dl> <ul> <li><b>/path/to/dir</b> <p>Use a local directory.</p> </li> <li><b>somehost:/path/to/dir</b> <p>Use given directory on a remote host via rsync over SSH.</p> </li> <li><b>rsync://somehost/module</b> <p>Use module on a remote rsyncd server (directly over the network).</p> </li> <li><b>somehost::module</b> <p>Use the rsync daemon protocol over SSH to the given host. See “USING RSYNC-DAEMON FEATURES VIA A REMOTE-SHELL CONNECTION” in <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)</p>  </li>
</ul> <dl> 
 
<dd>All forms of SOURCE are passed directly to rsync, so you can do things like add “user@” before the host on any remote forms. For more about what rsync can do, see its manual page, of course.</dd> 
 
<dd>For the last form, however, we do a little magic. rsync treats the last two forms equivalently, so we overload the last form by automatically passing “-e ssh” to rsync when we see it. This hack lets us tell slack to use this nice feature of rsync just using the SOURCE config option.</dd>
</dl><dl> 
<dt><b>ROOT</b></dt> 
<dd>The root filesystem into which to install slack roles. Usually '<i>/</i>'.</dd> 
<dt><b>ROLE_LIST</b></dt> 
<dd>The location of the role list, which lists the roles to be installed by default on each host. <p>This can be a path relative to the source, or can be an entirely separate location if it starts with a slash or a hostname (optionally preceeded by user@).</p> </dd> 
<dt><b>CACHE</b></dt> 
<dd>A local cache directory, used as a local mirror of the SOURCE.</dd> 
<dt><b>STAGE</b></dt> 
<dd>A local staging directory, used as an intermediate stage when installing files.</dd> 
<dt><b>BACKUP_DIR</b></dt> 
<dd>A directory in which to keep dated backups for rollbacks.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>A typical file might look like this:</p>
<p> <br/> # slack.conf configuration file <br/> SOURCE=slack-master:/slack # source is on a remote <br/> # host named &quot;slack-master&quot; <br/> ROLE_LIST=slack-master:/roles.conf <br/> ROOT=/ <br/> CACHE=/var/cache/slack <br/> STAGE=/var/lib/slack/stage <br/> BACKUP_DIR=/var/lib/slack/backups</p>
 <h2>FILES</h2>
<p><i>/etc/slack.conf</i></p> <h2>SEE ALSO</h2>
<p><b>slack</b>(8), <b><a href="/docs/linux/man/1-rsync/">rsync</a></b>(1)</p>
