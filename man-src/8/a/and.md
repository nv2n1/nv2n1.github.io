---
title: "and(8)"
name: "and"
section: "8"
letter: "a"
url: "/docs/linux/man/8-and/"
description: "and – auto nice daemon"
---

<p>and – auto nice daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>and [-htvsxf] [-i interval] [-c /path/to/and.conf] [-d /path/to/and.priorities]</code></pre><h2>VERSION</h2>
<p>This manual page documents <b>and</b> version 1.2.2.</p>
 <h2>DESCRIPTION</h2>
<p>The auto nice daemon activates itself in certain intervals and renices and even kills jobs according to their priority and CPU usage.</p>
<p>Renice levels and kill signals can be defined in terms of users, groups, and commands. Wildcards can be specified for any of these. In addition, commands can be specified using POSIX regular expressions. To allow for network-wide configuration and priority files, a mechanism for hostname-based evaluation is provided, again supporting regular expressions for specifying host names.</p>
<p>Jobs owned by root are left alone. Jobs are never increased in their priority.</p>
<p>Here are some real-world examples:</p>
<p>A certain user is notorious for wasting CPU with next-to-irrelevant jobs. One line is sufficient to renice all of his jobs to about 19. This is a typical situation for a LART (Luser's Attitude Readjustment Tool) like <b>and.</b></p>
<p>A CPU server is dedicated to a certain group, but others may also use it when it's idle. Just define default nice levels of e.g. 18 and a lower nice level for the privileged group, say nice level 12.</p>
<p>A certain web browser who shall remain unnamed tends to go berserk once in a while. You can configure <b>and</b> to kill -9 it after e.g. 20 CPU minutes.</p>

 <h2>COMMAND-LINE OPTIONS</h2>
<dl> 
<dt><b>-c /path/to/and.conf</b></dt> 
<dd>Specifies the configuration file. If this flag is omitted, <i>/etc/and.conf</i> is used instead.  </dd> 
<dt><b>-d /path/to/and.priorities</b></dt> 
<dd>Specifies the priority database file. If this flag is omitted, <i>/etc/and.priorities</i> is used instead.  </dd> 
<dt><b>-h</b></dt> 
<dd>Produces a short help text.  </dd> 
<dt><b>-i interval</b></dt> 
<dd>Sets the interval between nice level checks. This flag overrides the interval specified in the configuration file, if any. The default interval of <i>60</i> seconds is used if neither -i nor an interval directive in the configuration file is given.  </dd> 
<dt><b>-s</b></dt> 
<dd>Log to stdout. Without this switch, logging goes to syslog (normal operations) or <i>./debug.and</i> (test mode). Useful for debugging config files.  </dd> 
<dt><b>-t</b></dt> 
<dd>Run in test mode only, i.e. don't really renice or kill anything. In this mode, logging goes into <i>./debug.and</i> instead of syslog.  </dd> 
<dt><b>-v</b></dt> 
<dd>Increase verbosity. For maximum verbosity, this flag can be specified multiple times. Be warned that this will blow up your log files, so you should use it in test mode only.  </dd> 
<dt><b>-x</b></dt> 
<dd>Run in full operational mode, i.e. really renice or kill things. This is the default.  </dd> 
<dt><b>-f</b></dt> 
<dd>Foreground mode. Don't daemonize.  </dd>
</dl> <h2>SIGNALS</h2>
<p>On <b>kill -HUP</b> the auto nice daemon will reload its configuration file and priority database.</p>

 <h2>FILES</h2>
<dl> 
<dt><b>/etc/and.conf</b></dt> 
<dd>General configuration file. Stores default nice level, default interval, the &quot;time zones&quot; and the database lookup affinity.  </dd> 
<dt><b>/etc/and.priorities</b></dt> 
<dd>The priority database (in plain text). Contains the (user, group, command, nicelevels) tuples.  </dd> 
<dt>Both files have their own manual pages.</dt> 
 
<dt><b>./debug.and</b></dt> 
<dd>Contains logging and status information for debugging purposes. Used in test mode only.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>and.conf</b>(5), <b>and.priorities</b>(5), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/7-regex/">regex</a></b>(7), <b>renice</b>(8)</p>

 <h2>INTERNET</h2>
<p><b>http://and.sourceforge.net/</b></p>

 <h2>AUTHOR</h2>
<p>The auto nice daemon and this manual page were written by Patrick Schemitz &lt;schemitz@users.sourceforge.net&gt;</p>
