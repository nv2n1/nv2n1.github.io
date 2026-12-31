---
title: "anacron(8)"
name: "anacron"
section: "8"
letter: "a"
url: "/docs/linux/man/8-anacron/"
description: "anacron – runs commands periodically"
---

<p>anacron – runs commands periodically</p> <h2>SYNOPSIS</h2>
<pre><code>anacron [-s] [-f] [-n] [-d] [-q] [-v] [-Q] [-t anacrontab] [-S spooldir] [job] ...
anacron [-S spooldir] -u [-t anacrontab] [job] ...
anacron [-V|-h]
anacron -T [-t anacrontab]
anacron -H file
anacron --list-obsolete-timestamp-files [-t anacrontab] [-S spooldir]</code></pre><h2>DESCRIPTION</h2>
<p>Anacron can be used to execute commands periodically, with a frequency specified in days. Unlike <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), it does not assume that the machine is running continuously. Hence, it can be used on machines that aren't running 24 hours a day, to control daily, weekly, and monthly jobs that are usually controlled by <b>cron</b>.</p>
<p>When executed, Anacron reads a list of jobs from a configuration file, normally <i>/etc/anacrontab</i> (see <b><a href="/docs/linux/man/5-anacrontab/">anacrontab</a></b>(5)). This file contains the list of jobs that Anacron controls. Each job entry specifies a period in days, a delay in minutes, a unique job identifier, and a shell command.</p>
<p>For each job, Anacron checks whether this job has been executed in the last n days, where n is the period specified for that job. If not, Anacron runs the job's shell command, after waiting for the number of minutes specified as the delay parameter.</p>
<p>After the command exits, Anacron records the date in a special timestamp file for that job, so it can know when to execute it again. Only the date is used for the time calculations. The hour is not used.</p>
<p>When there are no more jobs to be run, Anacron exits.</p>
<p>Anacron only considers jobs whose identifier, as specified in the <i>anacrontab</i> matches any of the <i>job</i> command-line arguments. The <i>job</i> arguments can be shell wildcard patterns (be sure to protect them from your shell with adequate quoting). Specifying no <i>job</i> arguments, is equivalent to specifying &quot;*&quot;. (That is, all jobs will be considered).</p>
<p>Unless the <b>-d</b> option is given (see below), Anacron forks to the background when it starts, and the parent process exits immediately.</p>
<p>Unless the <b>-s</b> or <b>-n</b> options are given, Anacron starts jobs immediately when their delay is over. The execution of different jobs is completely independent.</p>
<p>If a job generates any output on its standard output or standard error, the output is mailed to the user running Anacron (usually root), or to the address contained by the MAILTO environment variable in the /etc/anacrontab file, if such exists.</p>
<p>Informative messages about what Anacron is doing are sent to <b>syslogd</b>(8) under facility <b>cron</b>, priority <b>notice</b>. Error messages are sent at priority <b>error</b>.</p>
<p>&quot;Active&quot; jobs (i.e. jobs that Anacron already decided to run and now wait for their delay to pass, and jobs that are currently being executed by Anacron), are &quot;locked&quot;, so that other copies of Anacron won't run them at the same time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Force execution of the jobs, ignoring the timestamps.</dd> 
<dt><b>-u</b></dt> 
<dd>Only update the timestamps of the jobs, to the current date, but don't run anything.</dd> 
<dt><b>-s</b></dt> 
<dd>Serialize execution of jobs. Anacron will not start a new job before the previous one finished.</dd> 
<dt><b>-n</b></dt> 
<dd>Run jobs now. Ignore the delay specifications in the <i>/etc/anacrontab</i> file. This options implies <b>-s</b>.</dd> 
<dt><b>-d</b></dt> 
<dd>Don't fork to the background. In this mode, Anacron will output informational messages to standard error, as well as to syslog. The output of jobs is mailed as usual.</dd> 
<dt><b>-q</b></dt> 
<dd>Suppress messages to standard error. Only applicable with <b>-d</b>.</dd> 
<dt><b>-v</b></dt> 
<dd>Enable verbose logging for debugging.</dd> 
<dt><b>-Q</b></dt> 
<dd>Enable quiet syslog.</dd> 
<dt><b>-t anacrontab</b></dt> 
<dd>Use specified anacrontab, rather than the default.</dd> 
<dt><b>-T</b></dt> 
<dd>Anacrontab testing. The configuration file will be tested for validity. If there is an error in the file, an error will be shown and anacron will return 1. Valid anacrontabs will return 0.</dd> 
<dt><b>-S spooldir</b></dt> 
<dd>Use the specified spooldir to store timestamps in. This option is required for users who wish to run anacron themselves.</dd> 
<dt><b>-l, --list-obsolete-timestamp-files</b></dt> 
<dd>Print obsolete timestamp files relative to anacrontab and spooldir.</dd> 
<dt><b>-H</b></dt> 
<dd>Print Base64 encoded hash of file for job in anacrontab, and exit.</dd> 
<dt><b>-V</b></dt> 
<dd>Print version information, and exit.</dd> 
<dt><b>-h</b></dt> 
<dd>Print short usage message, and exit.</dd>
</dl> <h2>SIGNALS</h2>
<p>After receiving a <b>SIGUSR1</b> signal, Anacron waits for running jobs, if any, to finish and then exits. This can be used to stop Anacron cleanly.</p> <h2>NOTES</h2>
<p>Make sure that the time-zone is set correctly before Anacron is started. (The time-zone affects the date). This is usually accomplished by setting the <b>TZ</b> environment variable, or by installing a <i>/usr/lib/zoneinfo/localtime</i> file. See <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3) for more information.</p>
<p>Timestamp files are created in the spool directory for each job in anacrontab. These are never removed automatically by anacron, and should be removed by hand if a job is no longer being scheduled.</p> <h2>DEBIAN-SPECIFIC CONFIGURATION</h2>
<p>On Debian-based systems, anacron will be activated hourly every day from 07:30 local time to 23:30 local time through cron job (on non-systemd systems where cron is installed and enabled) or systemd timer (on systemd-based systems). On activation, anacron will check if it missed some jobs. If yes, it will start those jobs after a short period of time.</p>
<p>By default, the hourly activation of anacron will not take place when the system is using battery and no AC power is connected to the computer. It is meant to reduce power usage and extend battery life, but such design might lead to unwanted results. Users may disable this feature and let anacron run regardless of power supply.</p>
<p>Please read Debian-specific documentation in <i>/usr/share/doc/anacron/README.Debian</i> file for detailed instruction in how to change such behaviour.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/anacrontab</i></dt> 
<dd>Contains specifications of jobs. See <b><a href="/docs/linux/man/5-anacrontab/">anacrontab</a></b>(5) for a complete description.</dd> 
<dt><i>/var/spool/anacron</i></dt> 
<dd>This directory is used by Anacron for storing timestamp files.</dd> 
<dt><i>/lib/systemd/system/anacron.service</i></dt> 
<dd>This file provides systemd service for anacron.</dd> 
<dt><i>/lib/systemd/system/anacron.timer</i></dt> 
<dd>This file provides systemd timer for anacron. Currently the service is triggered hourly through systemd timer.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-anacrontab/">anacrontab</a></b>(5), <b><a href="/docs/linux/man/8-cron/">cron</a></b>(8), <b><a href="/docs/linux/man/3-tzset/">tzset</a></b>(3)</p>
<p>The Anacron <i>README</i> file.</p>
<p>For Debian-specific modifications, please read <i>/usr/share/doc/anacron/README.Debian</i> file for detailed information.</p> <h2>BUGS</h2>
<p>Anacron never removes timestamp files. Remove unused files manually.</p>
<p>Anacron uses up to two file descriptors for each active job. It may run out of descriptors if there are more than about 125 active jobs (on normal kernels).</p>
<p>Mail comments, suggestions and bug reports to Debian's BTS for Anacron by emailing submit@bugs.debian.org&gt;.</p> <h2>AUTHOR</h2>
<p>Anacron was originally conceived and implemented by Christian Schwarz &lt;schwarz@monet.m.isar.de&gt;. The current implementation is a complete rewrite by Itai Tzur &lt;itzur@actcom.co.il&gt;.</p>
<p>The code base was maintained by Sean 'Shaleh' Perry &lt;shaleh@(debian.org|valinux.com)&gt;. During 2004–2006, it was maintained by Pascal Hakim &lt;pasc@(debian.org|redellipse.net)&gt;. During 2009–2014, it was maintained by Peter Eisentraut &lt;petere@debian.org&gt;.</p>
<p>Nowadays anacron in Debian is co-maintained by various developers from Debian Project.</p>
