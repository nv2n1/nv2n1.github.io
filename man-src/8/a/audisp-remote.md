---
title: "audisp-remote(8)"
name: "audisp-remote"
section: "8"
letter: "a"
url: "/docs/linux/man/8-audisp-remote/"
description: "audisp-remote – plugin for remote logging"
---

<p>audisp-remote – plugin for remote logging</p> <h2>SYNOPSIS</h2>
<pre><code>audisp-remote</code></pre><h2>DESCRIPTION</h2>
<p><b>audisp-remote</b> is a plugin for the audit event dispatcher that performs remote logging to an aggregate logging server. When the plugin is sent <b>SIGUSR1</b>, it writes a state report to <b>remote.state</b>.</p>
 <h2>TIPS</h2>
<p>If you are aggregating multiple machines, you should edit auditd.conf to set the name_format to something meaningful and the log_format to enriched. This way you can tell where the event came from and have the user name and groups resolved locally before it is sent off of the machine.</p>
 <h2>SIGNALS</h2>
<dl> 
<dt>SIGUSR1</dt> 
<dd>Causes the audisp-remote program to write a state report to <b>remote.state</b> in <b>/run/audit</b>. The <i>suspend</i> flag tells whether or not logging has been suspended. The <i>remote_ended</i> flag tells if the connection was broken by the server saying it can't log events. The <i>transport_ok</i> flag tells whether or not the connection to the remote server is healthy. The <i>queue_length</i> tells how many records are enqueued to be sent to the remote server. The <i>max_queued_length</i> shows the peak queue length since startup. The report also records glibc memory consumption when available.</dd> 
<dt>SIGUSR2</dt> 
<dd>Causes the audisp-remote program to resume logging if it were suspended due to an error.  </dd>
</dl> <h2>FILES</h2>
<p>/etc/audit/audisp-remote.conf /etc/audit/plugins.d/au-remote.conf /etc/audit/auditd.conf /run/audit/remote.state</p> <h2>SEE ALSO</h2>
<p><b>auditd.conf</b>(8), <b><a href="/docs/linux/man/5-auditd-plugins/">auditd-plugins</a></b>(5), <b><a href="/docs/linux/man/5-audisp-remote-conf/">audisp-remote.conf</a></b>(5).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
