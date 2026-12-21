---
title: "cron(8)"
name: "cron"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cron/"
description: "cron – daemon to execute scheduled commands (Vixie Cron)"
---

<p>cron – daemon to execute scheduled commands (Vixie Cron)</p> <h2>SYNOPSIS</h2>
<p>cron [-f] [-l] [-L loglevel] [-n fqdn] [-x debugflags]</p><p>cron [-N]</p><h2>DESCRIPTION</h2>
<p><b>cron</b> is directly invoked by <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) on entering multi-user runlevels.</p> <h2>OPTIONS</h2>
<p><b>-f</b></p>
<p>Stay in foreground mode, don't daemonize.</p>
<p><b>-l</b></p>
<p>Enable LSB compliant names for /etc/cron.d files. This setting, however, does not affect the parsing of files under <i>/etc/cron.hourly</i>, <i>/etc/cron.daily</i>, <i>/etc/cron.weekly</i> or <i>/etc/cron.monthly</i>.</p>
<p><b>-n </b><b></b><i>fqdn</i></p>
<p>Include the FQDN in the subject when sending mails. By default, <b>cron</b> will abbreviate the hostname.</p>
<p><b>-N </b></p>
<p>Run cron jobs Now, immediately, and exit. This option is useful to perform tests.</p>
<p><b>-L </b><b></b><i>loglevel</i></p>
<p>Tell <b>cron</b> what to log about <i>jobs</i> (errors are logged regardless of this value) as the sum of the following values:</p><p>1</p>
<p>will log the start of all cron jobs</p>
<p>2</p>
<p>will log the end of all cron jobs</p>
<p>4</p>
<p>will log all failed jobs (exit status != 0)</p>
<p>8</p>
<p>will log the process number of all cron jobs</p>
<p>The default is to log the start of all jobs (1). Logging will be disabled if <i>loglevel</i> is set to zero (0). A value of fifteen (15) will select all options.</p> <p><b>-x </b><b></b><i>debugflags</i></p>
<p>Tell <b>cron</b> to be more verbose and output debugging information; debugflags is the sum of those values:</p><p>1</p>
<p>&quot;ext&quot;: ...</p>
<p>2</p>
<p>&quot;sch&quot;: ...</p>
<p>4</p>
<p>&quot;proc&quot;: ...</p>
<p>8</p>
<p>&quot;pars&quot;: ...</p>
<p>16</p>
<p>&quot;load&quot;: ..</p>
<p>32</p>
<p>&quot;misc&quot;: ...</p>
<p>64</p>
<p>&quot;test&quot;: ...</p>
<p>128</p>
<p>&quot;bit&quot;: ...</p>
 <h2>NOTES</h2>
<p><b>cron</b> searches its spool area (<i>/var/spool/cron/crontabs/</i>) for crontab files (which are named after accounts in <i>/etc/passwd</i>); crontabs found are loaded into memory. Note that crontabs in this directory should not be accessed directly - the <b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1) command should be used to access and update them.</p>
<p><b>cron</b> also reads <i>/etc/crontab</i>, which is in a slightly different format (see <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5)). In Debian, the content of <i>/etc/crontab</i> is predefined to run programs under <i>/etc/cron.hourly</i>, <i>/etc/cron.daily</i>, <i>/etc/cron.weekly</i> and <i>/etc/cron.monthly</i>. This configuration is specific to Debian, see the note under <i>DEBIAN SPECIFIC</i> below.</p>
<p>Additionally, in Debian, <b>cron</b> reads the files in the <i>/etc/cron.d</i> directory. <b>cron</b> treats the files in <i>/etc/cron.d</i> as in the same way as the <i>/etc/crontab</i> file (they follow the special format of that file, i.e. they include the <i>user</i> field). However, they are independent of <i>/etc/crontab</i>: they do not, for example, inherit environment variable settings from it. This change is specific to Debian see the note under <i>DEBIAN SPECIFIC</i> below.</p>
<p>Like <i>/etc/crontab</i>, the files in the <i>/etc/cron.d</i> directory are monitored for changes. The system administrator may create cron jobs in <i>/etc/cron.d/</i> with file names like &quot;local&quot; or &quot;local-foo&quot;.</p>
<p><i>/etc/crontab</i> and the files in <i>/etc/cron.d</i> must be owned by root, and must not be group- or other-writable. In contrast to the spool area, the files under <i>/etc/cron.d</i> or the files under <i>/etc/cron.hourly</i>, <i>/etc/cron.daily</i>, <i>/etc/cron.weekly</i> and <i> /etc/cron.monthly</i> may also be symlinks, provided that both the symlink and the file it points to are owned by root. The files under <i>/etc/cron.d</i> do not need to be executable, while the files under <i>/etc/cron.hourly</i>, <i>/etc/cron.daily</i>, <i>/etc/cron.weekly</i> and <i>/etc/cron.monthly</i> do, as they are run by run-parts (see <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8) for more information).</p>
<p><b>cron</b> then wakes up every minute, examining all stored crontabs, checking each command to see if it should be run in the current minute. When executing commands, any output is mailed to the owner of the crontab (or to the user named in the <b>MAILTO</b> environment variable in the crontab, if such exists) from the owner of the crontab (or from the email address given in the <b>MAILFROM</b> environment variable in the crontab, if such exists). The children copies of cron running these processes have their name coerced to uppercase, as will be seen in the syslog and <b><a href="/docs/linux/man/1-ps/">ps</a></b>(1) output.</p>
<p>Additionally, <b>cron</b> checks each minute to see if its spool directory's modtime (or the modtime on the <i>/etc/crontab</i> file) has changed, and if it has, <b>cron</b> will then examine the modtime on all crontabs and reload those which have changed. Thus <b>cron</b> need not be restarted whenever a crontab file is modified. Note that the <b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1) command updates the modtime of the spool directory whenever it changes a crontab.</p>
<p>Special considerations exist when the clock is changed by less than 3 hours, for example at the beginning and end of daylight savings time. If the time has moved forwards, those jobs which would have run in the time that was skipped will be run soon after the change. Conversely, if the time has moved backwards by less than 3 hours, those jobs that fall into the repeated time will not be re-run.</p>
<p>Only jobs that run at a particular time (not specified as @hourly, nor with '*' in the hour or minute specifier) are affected. Jobs which are specified with wildcards are run based on the new time immediately.</p>
<p>Clock changes of more than 3 hours are considered to be corrections to the clock, and the new time is used immediately.</p>
<p><b>cron</b> logs its action to the syslog facility 'cron', and logging may be controlled using the standard <b>syslogd</b>(8) facility.</p> <h2>ENVIRONMENT</h2>
<p>If configured in <i>/etc/default/cron</i> in Debian systems, the <b>cron</b> daemon localisation settings environment can be managed through the use of <i>/etc/environment</i> or through the use of <i>/etc/default/locale</i> with values from the latter overriding values from the former. These files are read and they will be used to setup the <b>LANG</b>, <b>LC_ALL</b>, and <b>LC_CTYPE</b> environment variables. These variables are then used to set the charset of mails, which defaults to 'C'.</p>
<p>This does <i>NOT</i> affect the environment of tasks running under <b>cron</b>. For more information on how to modify the environment of tasks, consult <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5).</p>
<p>The daemon will use, if present, the definition from <i>/etc/localtime</i> for the timezone.</p>
<p>The environment can be redefined in user's crontab definitions but <b>cron</b> will only handle tasks in a single timezone.</p> <h2>DEBIAN SPECIFIC</h2>
<p>Debian introduces some changes to <b>cron</b> that were not originally available upstream. The most significant changes introduced are:</p>

<p>•Support for <i>/etc/cron.{hourly,daily,weekly,monthly}</i> via<i>/etc/crontab</i>,</p>

<p>•Support for <i>/etc/cron.d</i> (drop-in dir for package crontabs),</p>

<p>•PAM support,</p>

<p>•SELinux support,</p>

<p>•auditlog support,</p>

<p>•DST and other time-related changes/fixes,</p>

<p>•SGID <a href="/docs/linux/man/1-crontab/">crontab</a>(1) instead of SUID root,</p>

<p>•Debian-specific file locations and commands,</p>

<p>•Debian-specific configuration (/etc/default/cron),</p>

<p>•numerous other smaller features and fixes.</p>
<p>Support for <i>/etc/cron.hourly</i>, <i>/etc/cron.daily</i>, <i>/etc/cron.weekly</i> and <i>/etc/cron.monthly</i> is provided in Debian through the default setting of the <i>/etc/crontab</i> file (see the system-wide example in <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5)). The default system-wide crontab contains four tasks: run every hour, every day, every week and every month. Each of these tasks will execute <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8) providing each one of the directories as an argument. These tasks are disabled if <b><a href="/docs/linux/man/8-anacron/">anacron</a></b>(8) is installed (except for the hourly task) to prevent conflicts between both daemons.</p>
<p>As described above, the files under these directories have to pass some sanity checks including the following: be executable, be owned by root, not be writable by group or other and, if symlinks, point to files owned by root. Additionally, the file names must conform to the filename requirements of <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8): they must be entirely made up of letters, digits and can only contain the special signs underscores ('_') and hyphens ('-'). Any file that does not conform to these requirements will not be executed by <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8). For example, any file containing dots will be ignored. This is done to prevent cron from running any of the files that are left by the Debian package management system when handling files in /etc/cron.d/ as configuration files (i.e. files ending in .dpkg-dist, .dpkg-orig, .dpkg-old, and .dpkg-new).</p>
<p>This feature can be used by system administrators and packages to include tasks that will be run at defined intervals. Files created by packages in these directories should be named after the package that supplies them.</p>
<p>Support for <i>/etc/cron.d</i> is included in the <b>cron</b> daemon itself, which handles this location as the system-wide crontab spool. This directory can contain any file defining tasks following the format used in <i>/etc/crontab</i>, i.e. unlike the user cron spool, these files must provide the username to run the task as in the task definition.</p>
<p>Files in this directory have to be owned by root, do not need to be executable (they are configuration files, just like <i>/etc/crontab</i>) and must conform to the same naming convention as used by <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8) : they must consist solely of upper- and lower-case letters, digits, underscores, and hyphens. This means that they <i>cannot</i> contain any dots. If the <b>-l</b> option is specified to <b>cron</b> (this option can be setup through <i>/etc/default/cron</i>, see below), then they must conform to the LSB namespace specification, exactly as in the <i>--lsbsysinit</i> option in <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8).</p>
<p>The intended purpose of this feature is to allow packages that require finer control of their scheduling than the <i>/etc/cron.{hourly,daily,weekly,monthly}</i> directories to add a crontab file to <i>/etc/cron.d</i>. Such files should be named after the package that supplies them.</p>
<p>Also, the default configuration of <b>cron</b> is controlled by <i>/etc/default/cron</i> which is read by the init.d script that launches the <b>cron</b> daemon. This file determines whether cron will read the system's environment variables and makes it possible to add additional options to the <b>cron</b> program before it is executed, either to configure its logging or to define how it will treat the files under <i>/etc/cron.d</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-crontab/">crontab</a></b>(1), <b><a href="/docs/linux/man/5-crontab/">crontab</a></b>(5), <b><a href="/docs/linux/man/8-run-parts/">run-parts</a></b>(8)</p> <h2>AUTHORS</h2>
<p><b>Paul Vixie</b> &lt;paul@vix.com&gt;</p>
<p>Wrote this manpage (1994).</p>
<p><b>Steve Greenland</b> &lt;stevegr@debian.org&gt;</p>
<p>Maintained the package (1996-2005).</p>
<p><b>Javier Fernández-Sanguino Peña</b> &lt;jfs@debian.org&gt;</p>
<p>Maintained the package (2005-2014).</p>
<p><b>Christian Kastner</b> &lt;ckk@debian.org&gt;</p>
<p>Maintained the package (2010-2016).</p>
<p><b>Georges Khaznadar</b> &lt;georgesk@debian.org&gt;</p>
<p>Maintained the package (2022-2024).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1994 Paul Vixie <br/>
</p>
<p>Distribute freely, except: don't remove my name from the source or documentation (don't take credit for my work), mark your changes (don't get me blamed for your possible bugs), don't alter or remove this notice. May be sold if buildable source is provided to buyer. No warranty of any kind, express or implied, is included with this software; use at your own risk, responsibility for damages (if any) to anyone resulting from the use of this software rests entirely with the user.</p>
<p>Since year 1994, many modifications were made in this manpage, authored by Debian Developers which maintained cron(TM); above is a short list, more information can be found in the file <i>/usr/share/doc/cron/copyright</i>.</p>
