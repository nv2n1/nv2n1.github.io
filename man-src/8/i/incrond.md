---
title: "incrond(8)"
name: "incrond"
section: "8"
letter: "i"
url: "/docs/linux/man/8-incrond/"
description: "incrond – inotify cron (incron) daemon"
---

<p>incrond – inotify cron (incron) daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>incrond [ -f file ] [ -n | -k ]</code></pre><h2>DESCRIPTION</h2>
<p>The inotify cron daemon (<i>incrond</i>) is a daemon which monitors filesystem events and executes commands defined in system and user tables. It's use is generally similar to <i><a href="/docs/linux/man/8-cron/">cron</a></i>(8).</p>
<p><i>incrond</i> can be started from /etc/rc, /etc/rc.local and so on. It daemonizes itself (returns immediately) and doesn't need to be started with &amp; and through <i><a href="/docs/linux/man/1-nohup/">nohup</a></i>(1). It can be run on foreground too.</p>
<p><i>incrond</i> uses two categories of tables <i><a href="/docs/linux/man/5-incrontab/">incrontab</a></i>(5). System tables are usually located in /etc/incron.d and are maintained outside of incron (e.g. by various applications). These tables work on root rights level and thus any file may be watched and commands are executed with root privileges.</p>
<p>User tables are located in /var/spool/incron by default and have names based on user accounts. These tables use users' access rights, thus only files which the user may access are watched. Commands are executed with users' privileges.</p>
<p>If a table (incrontab) is changed <i>incrond</i> reacts immediately and reloads the table. Currently running child processes (commands) are not affected.</p>
<p>There are two files determining whether an user is allowed to use incron. These files have very simple syntax - one user name per line. If /etc/incron.allow exists the user must be noted there to be allowed to use incron. Otherwise if /etc/incron.deny exists the user must not be noted there to use incron. If none of these files exists there is no other restriction whether anybody may use incron. Location of these files can be changed in the configuration.</p>
<p>The daemon itself is currently not protected against looping. If a command executed due to an event causes the same event it leads to an infinite loop unless a flag mask containing loopable=true is specified. Please beware of this and do not allow permission for use incron to unreliable users.</p>

<p><b>-n</b> (or <b>--foreground</b>) option causes running on foreground. This is useful especially for testing, debugging and optimization.</p>
<p><b>-k</b> (or <b>--kill</b>) option terminates a running instance of <b>incrond</b>.</p>
<p><b>-f &lt;FILE&gt;</b> (or <b>--config=&lt;FILE&gt;</b>) option specifies another location for the configuration file (/etc/incron.conf is used by default).</p>
<p><b>Environment variables:</b> For system tables, the default (the same as for incrond itself) environment variable set is used. The same applies to root's table. For non-root user tables, the whole environment is cleared and then only these variables are set: LOGNAME, USER, USERNAME, SHELL, HOME and PATH. The variables (except PATH) take values from the user database (e.g. /etc/passwd). The PATH variable is set to /usr/local/bin:/usr/bin:/bin:/usr/X11R6/bin.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-incrontab/">incrontab</a>(1), <a href="/docs/linux/man/5-incrontab/">incrontab</a>(5), <a href="/docs/linux/man/5-incron-conf/">incron.conf</a>(5)</p> <h2>BUGS</h2>
<p>incrond is currently not resistant against looping.</p> <h2>AUTHOR</h2>
<p>Andreas Altair Redmer &lt;altair.ibn.la.ahad.sy@gmail.com&gt; (please report bugs to https://github.com/ar-/incron/issues ). Lukas Jelinek &lt;lukas@aiken.cz&gt;.</p> <h2>COPYING</h2>
<p>This program is free software. It can be used, redistributed and/or modified under the terms of the GNU General Public License, version 2.</p>
