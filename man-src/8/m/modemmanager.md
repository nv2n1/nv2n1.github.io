---
title: "modemmanager(8)"
name: "modemmanager"
section: "8"
letter: "m"
url: "/docs/linux/man/8-modemmanager/"
description: "ModemManager – mobile broadband modem management daemon"
---

<p>ModemManager – mobile broadband modem management daemon</p>
 <h2>SYNOPSIS</h2>
<pre><code>ModemManager [OPTION...]</code></pre><h2>DESCRIPTION</h2>
<p>ModemManager provides a unified high level API for communicating with mobile broadband modems, regardless of the protocol used to communicate with the actual device (Generic AT, vendor-specific AT, QCDM, QMI, MBIM...).</p>
<p>ModemManager is a DBus-based system daemon and is not meant to be used directly from the command line.</p>
 <h2>APPLICATION OPTIONS</h2>
<dl> 
<dt><b>--filter-policy=&lt;policy&gt;</b></dt> 
<dd>Specify which ports are probed and how:</dd>
</dl> <dl> 
<dt><b>'ALLOWLIST-ONLY'</b></dt> 
<dd>Only devices or ports explicitly allowlisted with the 'ID_MM_DEVICE_PROCESS' udev tag are probed.</dd> 
<dt><b>'STRICT'</b></dt> 
<dd>Only the TTY ports that are heuristically determined to be very likely to be modem ports are probed. Nay end up ignoring some devices.</dd>
</dl> <dl> 
<dt><b>--no-auto-scan</b></dt> 
<dd>Fully disable udev-based auto-scan looking for devices.</dd> 
<dt><b>--initial-kernel-events=&lt;filename&gt;</b></dt> 
<dd>Specify location of the file where the list of initial kernel events is available. The ModemManager daemon will process this file on startup.</dd> 
<dt><b>--debug</b></dt> 
<dd>Runs ModemManager with &quot;DEBUG&quot; log level and without daemonizing. This is useful for debugging, as it directs log output to the controlling terminal in addition to syslog.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the ModemManager software version and exit.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Show application options.  </dd>
</dl> <h2>LOGGING OPTIONS</h2>
<dl> 
<dt><b>--log-level=&lt;level&gt;</b></dt> 
<dd>Sets how much information ModemManager sends to the log destination (usually syslog's &quot;daemon&quot; facility). By default, only informational, warning, and error messages are logged. Given level must be one of &quot;ERR&quot;, &quot;WARN&quot;, &quot;INFO&quot; or &quot;DEBUG&quot;.</dd> 
<dt><b>--log-file=&lt;filename&gt;</b></dt> 
<dd>Specify location of the file where ModemManager will dump its log messages, instead of syslog.</dd> 
<dt><b>--log-journal</b></dt> 
<dd>Output log message to the systemd journal.</dd> 
<dt><b>--log-timestamps</b></dt> 
<dd>Include absolute timestamps in the log output.</dd> 
<dt><b>--log-relative-timestamps</b></dt> 
<dd>Include timestamps, relative to the start time of the daemon, in the log output.  </dd>
</dl> <h2>TEST OPTIONS</h2>
<dl> 
<dt><b>--test-session</b></dt> 
<dd>Run the ModemManager daemon in the Session bus instead of the System bus.</dd> 
<dt><b>--test-enable</b></dt> 
<dd>Enable the Test DBus interface in the daemon.</dd> 
<dt><b>--test-plugin-dir=[PATH]</b></dt> 
<dd>Specify an alternate directory where the daemon should look for vendor plugins.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Aleksander Morgado &lt;aleksander@aleksander.es&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mmcli/">mmcli</a></b>(1), <b><a href="/docs/linux/man/8-networkmanager/">NetworkManager</a></b>(8)</p>
