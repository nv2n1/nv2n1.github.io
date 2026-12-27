---
title: "audisp-syslog(8)"
name: "audisp-syslog"
section: "8"
letter: "a"
url: "/docs/linux/man/8-audisp-syslog/"
description: "audisp-syslog – plugin to push audit events into syslog"
---

<p>audisp-syslog – plugin to push audit events into syslog</p> <h2>SYNOPSIS</h2>
<pre><code>audisp-syslog [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>audisp-syslog</b> is a plugin for the audit event dispatcher that wraps audit events back around to syslog. It can be passed three options: one which is the syslog facility, one that is the syslog level that all events are logged with, and one that determines if events should be interpreted. Valid facilities are LOG_LOCAL0 through 7, LOG_AUTH, LOG_AUTHPRIV, LOG_DAEMON, LOG_SYSLOG, and LOG_USER. Valid levels are LOG_DEBUG through LOG_EMERG. Setting these options is done in the /etc/audit/syslog.conf file on the args line.</p>
<p>If it is desired that events are interpreted, add the word <b>interpret</b> to the args line. This will cause all events to be interpreted. The drawback to this approach is that naive parsers can be tricked by an adversary that has the ability to name files, processes, or other user controlled objects.</p>
<p>If you are aggregating multiple machines, you should edit auditd.conf to set the name_format to something meaningful and the log_format to enriched. This way you can tell where the event came from and have the user name and groups resolved locally before it is sent off of the machine.</p>
 <h2>FILES</h2>
<p>/etc/audit/plugins/syslog.conf /etc/audit/auditd.conf</p> <h2>SEE ALSO</h2>
<p><b>auditd.conf</b>(8), <b>auditd-plugins</b>(5), <b><a href="/docs/linux/man/3-syslog/">syslog</a></b>(3).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
