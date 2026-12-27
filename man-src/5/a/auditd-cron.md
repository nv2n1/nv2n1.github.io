---
title: "auditd.cron(5)"
name: "auditd-cron"
section: "5"
letter: "a"
url: "/docs/linux/man/5-auditd-cron/"
description: "auditd.conf – time-based rotation of audit logs"
---

<p>auditd.conf – time-based rotation of audit logs</p> <h2>DESCRIPTION</h2>
<p>By default, the audit daemon (auditd) supports size-based log rotation, where logs are rotated once they reach a specified size, as configured in <i>/etc/audit/auditd.conf.</i> This manual describes an alternative method: time-based log rotation using <b>cron.</b> Using this approach, audit logs can be rotated at specified intervals (hourly, daily, weekly or on a custom date), regardless of their size.</p>
 <h2>CONFIGURATION</h2>
<p><b>1.Disable Size-Based Rotation:</b></p>
<p>To enable time-based log rotation, first disable <b>auditd's</b> built-in size-based rotation by setting the following parameter in <i>/etc/audit/auditd.conf:</i></p>

<p>max_log_file_action = ignore</p>
<p><b>2. Configure Log Retention:</b></p>
<p>The <b>num_logs</b> parameter determines the number of rotated log files to keep. For daily rotation, setting</p>

<p>num_logs = 7</p>
<p>ensures that logs from the last seven days are retained. However, on busy systems, audit logs may grow rapidly, potentially leading to a lack of disk space. To prevent this, ensure that the <b>space_left_action</b> parameter is configured to handle low-disk-space situations appropriately.</p>
<p><b>3. Apply Configuration Changes:</b></p>
<p>After modifying the main auditd configuration file, reload auditd to apply the changes:</p>

<p>auditctl --signal reload</p>
<p><b>4. Deploy the Rotation Script:</b></p>
<p>Copy the provided <b>auditd.cron</b> script to the appropriate cron directory ( <i>cron.daily</i> or <i>cron.hourly</i> or <i>cron.weekly</i> , depending on your rotation preference). Then, ensure the file has the correct SELinux labels:</p>

<p>cp /usr/share/doc/audit/auditd.cron /etc/cron.daily</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-auditd-conf/">auditd.conf</a></b>(5), <b><a href="/docs/linux/man/8-auditd/">auditd</a></b>(8), <b><a href="/docs/linux/man/8-cron/">cron</a>(8).</b></p>
 <h2>AUTHOR</h2>
<p>Attila Lakatos</p>
