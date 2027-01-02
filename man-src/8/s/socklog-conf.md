---
title: "socklog-conf(8)"
name: "socklog-conf"
section: "8"
letter: "s"
url: "/docs/linux/man/8-socklog-conf/"
description: "socklog-conf – sets up a socklog(8) service."
---

<p>socklog-conf – sets up a socklog(8) service.</p> <h2>SYNOPSIS</h2>
<pre><code>socklog-conf unix|inet|klog|ucspi-tcp acct logacct
socklog-conf notify acct grp</code></pre><h2>DESCRIPTION</h2>
<p><b>socklog-conf</b> creates <i>/etc/sv</i> if necessary and a subdirectory that runs the <b>unix</b>, <b>inet</b>, <b>ucspi-tcp</b> or <b>notify</b> service (see below for each service). Except for the notify service, <b>socklog-conf</b> also creates a log directory with subdirectories.</p>
<p><i>acct</i>, <i>logacct</i> and <i>grp</i> must not contain any special characters.</p> <h2>UNIX SERVICE</h2>
<p><b>socklog-conf</b> unix <i>acct</i> <i>logacct</i></p>
<p>Running <b>socklog-conf</b> with the 1st argument <i>unix</i>, <b>socklog-conf</b> creates the service directory <i>/etc/sv/socklog-unix</i> and the log directory <i>/var/log/socklog</i>.</p>
<p><b>socklog-conf</b> arranges for <b>socklog</b>(8) to run under the uid and gid of <i>acct</i> and to listen for syslog messages on <i>/dev/log</i>.</p>
<p>It also creates automatically rotated log directories in <i>/var/log/socklog</i>. The logs are owned by <i>logacct</i>. The corresponding <b>svlogd</b>(8) process runs under the uid and gid of <i>logacct</i>.</p>
<p>You can add the service to system-wide service supervision through the <b>update-service</b>(8) program:</p>
<p>update-service --add /etc/sv/socklog-unix</p> <h2>INET SERVICE</h2>
<p><b>socklog-conf</b> inet <i>acct</i> <i>logacct</i></p>
<p>Running <b>socklog-conf</b> with the 1st argument <i>inet</i>, <b>socklog-conf</b> creates the service directory <i>/etc/sv/socklog-inet</i> and the log directory <i>/var/log/socklog-inet</i>.</p>
<p><b>socklog-conf</b> arranges for <b>socklog</b>(8) to run under the uid and gid of <i>acct</i> and to listen for syslog messages on the UDP socket <i>0.0.0.0:514</i>.</p>
<p>It also creates automatically rotated log directories in <i>/var/log/socklog-inet</i>. The logs are owned by <i>logacct</i>. The corresponding <b>svlogd</b>(8) process runs under the uid and gid of <i>logacct</i>.</p>
<p>You can add the service to system-wide service supervision through the <b>update-service</b>(8) program:</p>
<p>update-service --add /etc/sv/socklog-inet</p> <h2>KLOG SERVICE</h2>
<p><b>socklog-conf</b> klog <i>acct</i> <i>logacct</i></p>
<p>Running <b>socklog-conf</b> with the 1st argument <i>klog</i>, <b>socklog-conf</b> creates the service directory <i>/etc/sv/socklog-klog</i> and the log directory <i>/var/log/socklog-klog</i>.</p>
<p><b>socklog-conf</b> arranges for <b>socklog</b>(8) to run under the uid and gid of <i>acct</i> and to read kernel messages from <i>/proc/kmsg</i> on Linux, or <i>/dev/socklog-klog</i> on BSD.</p>
<p>It also creates automatically rotated log directories in <i>/var/log/socklog-klog</i>. The logs are owned by <i>logacct</i>. The corresponding <b>svlogd</b>(8) process runs under the uid and gid of <i>logacct</i>.</p>
<p>You can add the service to system-wide service supervision through the <b>update-service</b>(8) program:</p>
<p>update-service --add /etc/sv/socklog-klog</p> <h2>UCSPI-TCP SERVICE</h2>
<p><b>socklog-conf</b> ucspi-tcp <i>acct</i> <i>logacct</i></p>
<p>Running <b>socklog-conf</b> with the 1st argument <i>ucspi-tcp</i>, <b>socklog-conf</b> creates the service directory <i>/etc/sv/socklog-ucspi-tcp</i> and the log directory <i>/var/log/socklog-ucspi-tcp</i>.</p>
<p><b>socklog-conf</b> arranges for <b>tcpsvd</b>(1) to run <b>socklog</b>(8) under the uid and gid of <i>acct</i> and to listen on the TCP socket <i>0.0.0.0:10116</i>.</p>
<p>It also creates automatically rotated log directories in <i>/var/log/socklog-ucspi-tcp</i>. The logs are owned by <i>logacct</i>. The corresponding <b>svlogd</b>(8) process runs under the uid and gid of <i>logacct</i>.</p>
<p>You can add the service to system-wide service supervision through the <b>update-service</b>(8) program:</p>
<p>update-service --add /etc/sv/socklog-ucspi-tcp</p> <h2>NOTIFY SERVICE</h2>
<p><b>socklog-conf</b> notify <i>acct</i> <i>grp</i></p>
<p>Running <b>socklog-conf</b> with the 1st argument <i>notify</i>, <b>socklog-conf</b> creates the service directory <i>/etc/sv/socklog-notify</i>.</p>
<p><b>socklog-conf</b> arranges for <b>uncat</b>(1) to run under the uid and gid of <i>acct</i> and to listen on the named pipe <i>/var/log/socklog/.notify</i>. The named pipe will have mode 0620, the uid of <i>acct</i> and the gid of <i>grp</i>.</p>
<p>All uids running a log service that is configured to push log events to the socklog-notify service must be member of the group <i>grp</i>.</p>
<p>You can add the service to system-wide service supervision through the <b>update-service</b>(8) program:</p>
<p>update-service --add /etc/sv/socklog-notify</p> <h2>SEE ALSO</h2>
<p>socklog(8), svlogd(8), <a href="/docs/linux/man/1-nc/">nc</a>(1), tryto(1), uncat(1), socklog-check(8), tcpsvd(8), sv(8), runsv(8), runsvdir(8)</p>
<p> <br/> https://smarden.org/socklog/ <br/> https://smarden.org/runit/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
