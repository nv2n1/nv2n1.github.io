---
title: "corosync-qnetd(8)"
name: "corosync-qnetd"
section: "8"
letter: "c"
url: "/docs/linux/man/8-corosync-qnetd/"
description: "corosync-qnetd – QNet daemon"
---

<p>corosync-qnetd – QNet daemon</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qnetd [-46dfhv] [-l listen_addr] [-p listen_port] [-s tls] [-c client_cert_required] [-m max_clients] [-S option=value[,option2=value2,...]]"</code></pre><h2>DESCRIPTION</h2>
<p><b>corosync-qnetd</b> is a daemon running outside of the cluster with the purpose of providing a vote to the <b>corosync-qdevice</b> model net. It's designed to support multiple clusters and be almost configuration and state free. New clusters are handled dynamically and no configuration file exists. It's also able to run as non-root user - which is recommended. Connection between the <b>corosync-qdevice</b> model net client can be optionally configured with TLS client certificate checking. The communication protocol between server and client is designed to be very simple and allow backwards compatibility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-4</b></dt> 
<dd>and its counterpart <b>-6</b> are used to force IPv4 or IPv6 communication. The default is to listen on both address families.</dd> 
<dt><b>-d</b></dt> 
<dd>Turn on debug logging. By default the messages sent to syslog are purely operational, this option sends additional debug messages. For bumping syslog messages priority to info, use the <b>-d</b> parameter twice.</dd> 
<dt><b>-f</b></dt> 
<dd>Do not daemonize, run in the foreground.</dd> 
<dt><b>-h</b></dt> 
<dd>Show short help text</dd> 
<dt><b>-v</b></dt> 
<dd>Show version and supported communication protocol messages/options.</dd> 
<dt><b>-l</b></dt> 
<dd>IP address to listen on. By default the daemon listens on all addresses (wildcard).</dd> 
<dt><b>-p</b></dt> 
<dd>TCP port to listen on. Default port is 5403.</dd> 
<dt><b>-s</b></dt> 
<dd>Determines if TLS should be used and can be one of <i>on/off/required</i> (the default is <i>on</i> ). <i>on</i> means TLS is enabled but the client is not required to start TLS, <i>off</i> means TLS is completely disabled, and <i>required</i> means TLS is required. <i>on</i> and <i>required</i> require the NSS database to be properly initialized by running the <b>corosync-qnetd-certutil</b> command.</dd> 
<dt><b>-c</b></dt> 
<dd>can be set to <i>on/off.</i> This option only makes sense if TLS is enabled. When <b>-c</b> is <i>on</i> a client is required to send its client certificate (default).</dd> 
<dt><b>-m</b></dt> 
<dd>Maximum simultaneous clients. The default is 0 which means no limit.</dd> 
<dt><b>-S</b></dt> 
<dd>Set advanced settings described in its own section below. This option shouldn't be generally used because most of the options are not safe to change.</dd>
</dl> <h2>UNPRIVILEGED USER CONFIGURATION</h2>
<p>It's generally recommended to run <b>corosync-qnetd</b> as a non root user. If you get a package from a distribution its highly possible that the packager has done all the hard work for you. If the installation is performed from source code, a few steps have to be taken.</p>
<p>First it's necessary to create an unprivileged user/group. The following commands can be used (executed as root):</p>

<pre># groupadd -r coroqnetd
# useradd -r -g coroqnetd -d / -s /sbin/nologin -c &quot;User for corosync-qnetd&quot; coroqnetd</pre>
<p>The next step is to set the correct owner and group on /etc/corosync/qnetd and /var/run/corosync-qnetd directories.</p>

<pre># chown -R coroqnetd:coroqnetd /etc/corosync/qnetd /var/run/corosync-qnetd</pre>
<p>Some systems have the /var/run directory on a tmpfs file system which gets discarded after a reboot. The solution is to use an initscript or systemd unit, because both of them takes care of the /var/run/corosync-qnetd creation and sets the correct owner and permissions.</p>
<p>The last step is to make sure <b>corosync-qnetd</b> is really executed as an unprivileged user. For initscript systems it's enough to set the line COROSYNC_QNETD_RUNAS in /etc/(sysconfig|default)/corosync-qnetd file. If the file is not already installed then use the one provided in the corosync source code (init/corosync-qnetd.sysconfig.example). For systemd, overwrite/copy the corosync-qnetd.service unit file and uncomment/change the &quot;User=&quot; directive.</p>
 <h2>TLS CONFIGURATION</h2>
<p>For TLS to work its necessary to create the NSS database. If pcs is used then the following steps are not needed because pcs does them automatically.</p>
<p><b>corosync-qnetd-certutil</b> is the tool to perform required actions. Just run:</p>

<pre># corosync-qnetd-certutil -i</pre>
<p>If TLS is not required then simply edit /etc/(sysconfig|default)/corosync-qnetd or systemd unit file and add the parameter <b>-s</b> <i>off</i> in the proper place.</p>
<p>Depending on configuration of NSS (stored in nss.config file usually in /etc/crypto-policies/back-ends/ directory) disabled ciphers or too short keys may be rejected. Proper solution is to regenerate NSS databases for both <b>corosync-qnetd</b> and <b>corosync-qdevice</b> daemons. As a quick workaround it's also possible to set environment variable <i>NSS_IGNORE_SYSTEM_POLICY=1</i> before running <b>corosync-qnetd</b> daemon.</p>
<p>When NSS is updated it may also be needed to upgrade database into new format. There is no consensus on recommended way, but following command seems to work just fine (if qnetd sysconfdir is set to /etc)</p>

<pre># certutil -N -d /etc/corosync/qnetd/nssdb -f /etc/corosync/qnetd/nssdb/pwdfile.txt</pre>
 <h2>ADVANCED SETTINGS</h2>
<p>Set by the <b>-S</b> option. The default value is shown in parentheses.</p>
<dl> 
<dt><b>listen_backlog</b></dt> 
<dd>Parameter passed to the listen syscall on the network socket. (10)</dd> 
<dt><b>max_client_send_buffers</b></dt> 
<dd>Maximum number of send buffers for one client. (32)</dd> 
<dt><b>max_client_send_size</b></dt> 
<dd>Maximum size of one send buffer (message) to be sent to a client. (32768)</dd> 
<dt><b>max_client_receive_size</b></dt> 
<dd>Maximum size of the receive buffer for a client message (maximum allowed message size received by client). (32768)</dd> 
<dt><b>nss_db_dir</b></dt> 
<dd>NSS database directory. (/etc/corosync/qnetd/nssdb)</dd> 
<dt><b>cert_nickname</b></dt> 
<dd>NSS nickname of qnetd server certificate. (QNetd Cert)</dd> 
<dt><b>heartbeat_interval_min</b></dt> 
<dd>Minimum heartbeat timeout accepted by server in ms. (1000)</dd> 
<dt><b>heartbeat_interval_max</b></dt> 
<dd>Maximum heartbeat timeout accepted by server in ms. (120000)</dd> 
<dt><b>dpd_enabled</b></dt> 
<dd>Dead peer detection enabled. (on)</dd> 
<dt><b>dpd_interval_coefficient</b></dt> 
<dd>Value is multiplied with heartbeat interval sent by qdevice client and used as a timeout for dead peer detection. (1.5)</dd> 
<dt><b>lock_file</b></dt> 
<dd>Lock file location. (/var/run/corosync-qnetd/corosync-qnetd.pid)</dd> 
<dt><b>local_socket_file</b></dt> 
<dd>Internal IPC socket file location. (/var/run/corosync-qnetd/corosync-qnetd.sock)</dd> 
<dt><b>local_socket_umask</b></dt> 
<dd>Octal value of umask used before creating of internal IPC socket file or empty if umask shouldn't be modified. ()</dd> 
<dt><b>local_socket_gid</b></dt> 
<dd>Sets the group ownership for the internal IPC socket file. This can be specified as a group name or a numeric GID. An empty value or the default of -1 leaves the group ownership unchanged. (-1)</dd> 
<dt><b>local_socket_backlog</b></dt> 
<dd>Parameter passed to listen syscall on the local socket. (10)</dd> 
<dt><b>ipc_max_clients</b></dt> 
<dd>Maximum allowed simultaneous IPC clients. (10)</dd> 
<dt><b>ipc_max_receive_size</b></dt> 
<dd>Maximum size of a message received by IPC client. (4096)</dd> 
<dt><b>ipc_max_send_size</b></dt> 
<dd>Maximum size of a message sent to an IPC client. (10485760)</dd> 
<dt><b>keep_active_partition_tie_breaker</b></dt> 
<dd>When tie happens prefer partition with members of previously active (quorate) partition. This is hard-coded behavior of LMS algorithm so this setting affects only FFSplit algorithm. (off)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-corosync-qnetd-tool/">corosync-qnetd-tool</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qnetd-certutil/">corosync-qnetd-certutil</a></b>(8) <b><a href="/docs/linux/man/8-corosync-qdevice/">corosync-qdevice</a></b>(8)</p> <h2>AUTHOR</h2>
<p>Jan Friesse</p>
