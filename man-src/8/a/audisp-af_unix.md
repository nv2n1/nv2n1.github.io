---
title: "audisp-af_unix(8)"
name: "audisp-af_unix"
section: "8"
letter: "a"
url: "/docs/linux/man/8-audisp-af_unix/"
description: "audisp-af_unix – plugin to push audit events to an af_unix socket"
---

<p>audisp-af_unix – plugin to push audit events to an af_unix socket</p> <h2>SYNOPSIS</h2>
<pre><code>audisp-af_unix [ OPTIONS ]</code></pre><h2>DESCRIPTION</h2>
<p><b>audisp-af_unix</b> is a plugin for the audit event dispatcher that sends audit events to an af_unix socket where other applications can read events. The <b>args</b> line of the <b>af_unix.conf</b> file expects three arguments: access mode, socket path, and output format, and optionally a fourth argument specifying the queue depth. The access mode determines the permissions for the socket and defaults to 0640. The socket path specifies where the socket will be created, with the default location being /run/audit/audispd_events. The output format determines the format in which events are delivered to the socket and supports two options: &quot;string&quot; and &quot;binary&quot;. The &quot;string&quot; format delivers events in a human-readable form, while the &quot;binary&quot; format delivers events in their binary representation, which is essential for applications that need to process events in binary and reconstruct headers accurately. If the output format is not specified, the plugin defaults to the &quot;string&quot; format. If no queue depth is specified, it defaults to 512.</p>
<p>The <b>af_unix.conf</b> file must also include the line <b>format = binary</b>. This setting specifies the input format that the <b>audisp-af_unix</b> plugin expects from the audit event dispatcher. It ensures that the input delivered to the plugin is in binary format, enabling the plugin to reconstruct headers in their proper binary structure.</p>
<p>When the plugin is sent <b>SIGUSR1</b>, it writes a state report to <b>af_unix.state</b>.</p>
 <h2>FILES</h2>
<p>/etc/audit/plugins/af_unix.conf /run/audit/audispd_events /run/audit/af_unix.state /etc/audit/auditd.conf</p> <h2>SEE ALSO</h2>
<p><b>auditd.conf</b>(8), <b>auditd-plugins</b>(5).</p> <h2>AUTHOR</h2>
<p>Steve Grubb</p>
