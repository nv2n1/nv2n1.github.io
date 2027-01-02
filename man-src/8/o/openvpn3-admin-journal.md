---
title: "openvpn3-admin-journal(8)"
name: "openvpn3-admin-journal"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-admin-journal/"
description: "openvpn3-admin-journal – OpenVPN 3 Linux - systemd-journald log viewer"
---

<p>openvpn3-admin-journal - OpenVPN 3 Linux - systemd-journald log viewer</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-admin journal [OPTIONS]
openvpn3-admin journal -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This is a convenience helper command to easily retrieve log entries for the OpenVPN 3 Linux stack. This command depends on the <b>net.openvpn.v3.log</b> service being configured to use the <b><a href="/docs/linux/man/8-systemd-journald/">systemd-journald</a></b>(8) service for logging.</p>
<p>The log entries presented using this command will only extract log entries for the OpenVPN 3 Linux backend D-Bus services.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--json</b></dt> 
<dd>By default the extracted log will be in traditional plain text format. This option will change the output to be a more verbose JSON format, which will include far more details for each log entry.</dd> 
<dt><b>--since</b><i> TIMESTAMP</i></dt> 
<dd>Without this being provided, it will retrieve all log entries available in the systemd-journal. The <b>TIMESTAMP</b> format is not strict, but the order of the values are important. The keywords <b>today</b> and <b>yesterday</b> are also valid. <p>These are all valid time-stamp values:</p> </dd>
</dl> 
<pre>--since 2022
--since 2022-11
--since 2022-12-05
--since &quot;2022-12-05 15:00&quot;
--since &quot;2022-12-05 15:00:40&quot;
--since today
--since yesterday
</pre>
<p>The first line will extract all log entries available starting with January 1, 2022. The second example will take all entries starting from November 1. The third one takes all log lines after December 5, 2022.</p>
<p>Using <b>today</b> will be the same as using today's date and <b>yesterday</b> will use date before today. Both retrieves all entries from midnight that day.</p>
<dl> 
<dt><b>--path</b><i> DBUS_PATH</i></dt> 
<dd>All OpenVPN 3 services, configuration profiles and VPN sessions uses unique D-Bus object paths. This information is stored in the systemd-journald, and you can retrieve log entries for only a specific service, configuration or VPN session.</dd>
</dl> 
<pre>--path /net/openvpn/v3/configuration/....
--path /net/openvpn/v3/sessions/....
</pre>
<p>The currently available paths can be found using the <b>openvpn3 configs-list</b>(1) and <b>openvpn3 sessions-list</b>(1) commands. Older paths can also be used, as long as they are still available in the <b>systemd-journald</b>. These paths are also available when retrieving them with JSON formatting.</p>
<dl> 
<dt><b>--sender</b><i> DBUS_NAME</i></dt> 
<dd>This is similar to the D-Bus path, each D-Bus service are given a unique bus name. This bus name counter is reset when the host is rebooted. Currently available bus names related to OpenVPN 3 Linux can be found by running <b>openvpn3-admin log-service --list-subscriptions</b>.</dd> 
<dt><b>--pid</b><i> PROCESS_ID</i></dt> 
<dd>In OpenVPN 3 Linux v27 and newer, the process ID (pid) of the process sending log events is preseved in the journal meta data section. The <i>--pid</i> option with the PID value of a service in the OpenVPN 3 Linux stack will extract only those log records.</dd> 
<dt><b>--interface</b><i> DBUS_INTERFACE</i></dt> 
<dd>This is yet another approach to filter out specific D-Bus services, but this filter is less specific. This will retrieve all records for a service, regardless of time, D-Bus path or bus name. <p>Some commonly used D-Bus interfaces:</p> </dd>
</dl> 
<pre>net.openvpn.v3.backends
net.openvpn.v3.configuration
net.openvpn.v3.log
net.openvpn.v3.netcfg
net.openvpn.v3.sessions
</pre>
<dl> 
<dt><b>--logtag</b><i> LOGTAG</i></dt> 
<dd>Each OpenVPN 3 Linux backend service which wants to send log events will be assigned a LogTag value. This is a fairly unique value. The currently used LogTag values can be extracted by running <b>openvpn3-admin log-service --list-subscriptions</b>. Older values can also be extracted as long as they can be found in the <b>systemd-journald</b>.</dd> 
<dt><b>--session-token</b><i> TOKEN</i></dt> 
<dd>This is specific to retrieve log events for a specific VPN session. The TOKEN value is the value given to the <b>openvpn3-service-client</b> process. This will only extract log entries for the VPN client process itself and no other support services (such as <b>openvpn3-service-netcfg</b>).</dd>
</dl><p>All of these filters can be combined to narrow down the amount of log data.</p> <h2>SEE ALSO</h2>
<p><b>openvpn3-service-log</b>(8)</p>
