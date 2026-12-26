---
title: "auditd(8)"
name: "auditd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-auditd/"
description: "auditd – The Linux Audit daemon"
---

<p>auditd – The Linux Audit daemon</p> <h2>SYNOPSIS</h2>
<pre><code>auditd [-f] [-l] [-n] [-s disable|enable|nochange] [-c &lt;config_dir&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><b>auditd</b> is the userspace component to the Linux Auditing System. It's responsible for writing audit records to the disk. Viewing the logs is done with the <b>ausearch</b> or <b>aureport</b> utilities. Configuring the audit system or loading rules is done with the <b>auditctl</b> utility. During startup, the rules in <i>/etc/audit/audit.rules</i> are read by <b>auditctl</b> and loaded into the kernel. Alternately, there is also an <b>augenrules</b> program that reads rules located in <i>/etc/audit/rules.d/</i> and compiles them into an audit.rules file. The audit daemon itself has some configuration options that the admin may wish to customize. They are found in the <b>auditd.conf</b> file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>leave the audit daemon in the foreground for debugging. Messages also go to stderr rather than the audit log.</dd> 
<dt><b>-l</b></dt> 
<dd>allow the audit daemon to follow symlinks for config files.</dd> 
<dt><b>-n</b></dt> 
<dd>no fork. This is useful for running off of inittab or systemd.</dd> 
<dt><b>-s=<i>ENABLE_STATE</i></b></dt> 
<dd>specify when starting if auditd should change the current value for the kernel enabled flag. Valid values for ENABLE_STATE are &quot;disable&quot;, &quot;enable&quot; or &quot;nochange&quot;. The default is to enable (and disable when auditd terminates). The value of the enabled flag may be changed during the lifetime of auditd using 'auditctl -e'.</dd> 
<dt><b>-c</b></dt> 
<dd>Specify alternate config file directory. Note that this same directory will be passed to the dispatcher. (default: /etc/audit/)</dd>
</dl> <h2>SIGNALS</h2>
<dl> 
<dt><b>SIGHUP</b></dt> 
<dd>causes auditd to reconfigure. This means that auditd re-reads the configuration file. If there are no syntax errors, it will proceed to implement the requested changes. If the reconfigure is successful, a DAEMON_CONFIG event is recorded in the logs. If not successful, error handling is controlled by space_left_action, admin_space_left_action, disk_full_action, and disk_error_action parameters in auditd.conf.  </dd> 
<dt><b>SIGTERM</b></dt> 
<dd>caused auditd to discontinue processing audit events, write a shutdown audit event, and exit.  </dd> 
<dt><b>SIGUSR1</b></dt> 
<dd>causes auditd to immediately rotate the logs. It will consult the max_log_file_action to see if it should keep the logs or not.  </dd> 
<dt><b>SIGUSR2</b></dt> 
<dd>causes auditd to attempt to resume logging and passing events to plugins. This is usually needed after logging has been suspended or the internal queue is overflowed. Either of these conditions depends on the applicable configuration settings.</dd> 
<dt><b>SIGCONT</b></dt> 
<dd>causes auditd to dump a report of internal state to /run/audit/auditd.state.  </dd>
</dl> <h2>EXIT CODES</h2>
<dl> 
<dt><b>1</b></dt> 
<dd>Cannot adjust priority, daemonize, open audit netlink, write the pid file, start up plugins, resolve the machine name, set audit pid, or other initialization tasks.  </dd> 
<dt><b>2</b></dt> 
<dd>Invalid or excessive command line arguments  </dd> 
<dt><b>4</b></dt> 
<dd>The audit daemon doesn't have sufficient privilege  </dd> 
<dt><b>6</b></dt> 
<dd>There is an error in the configuration file  </dd>
</dl> <h2>FILES</h2>
<p><b>/etc/audit/auditd.conf</b> - configuration file for audit daemon</p>
<p><b>/etc/audit/audit.rules</b> - audit rules to be loaded at startup</p>
<p><b>/etc/audit/rules.d/</b> - directory holding individual sets of rules to be compiled into one file by augenrules.</p>
<p><b>/etc/audit/plugins.d/</b> - directory holding individual plugin configuration files.</p>
<p><b>/etc/audit/audit-stop.rules</b> - These rules are loaded when the audit daemon stops.</p>
<p><b>/run/audit/auditd.state</b> - report about internal state.</p>
 <h2>NOTES</h2>
<p>A boot param of audit=1 should be added to ensure that all processes that run before the audit daemon starts is marked as auditable by the kernel. Not doing that will make a few processes impossible to properly audit.</p>
<p>The audit daemon can receive audit events from other audit daemons via the audisp-remote plugin. The audit daemon may be linked with tcp_wrappers to control which machines can connect. If this is the case, you can add an entry to hosts.allow and deny.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a></b>(5), <b>auditd-plugins</b>(5), <b><a href="/docs/linux/man/8-ausearch/">ausearch</a></b>(8), <b><a href="/docs/linux/man/8-aureport/">aureport</a></b>(8), <b><a href="/docs/linux/man/8-auditctl/">auditctl</a></b>(8), <b><a href="/docs/linux/man/8-augenrules/">augenrules</a></b>(8), <b><a href="/docs/linux/man/7-audit-rules/">audit.rules</a></b>(7).</p>
 <h2>AUTHOR</h2>
<p>Steve Grubb</p>
