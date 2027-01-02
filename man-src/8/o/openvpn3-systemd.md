---
title: "openvpn3-systemd(8)"
name: "openvpn3-systemd"
section: "8"
letter: "o"
url: "/docs/linux/man/8-openvpn3-systemd/"
description: "openvpn3-systemd – OpenVPN 3 Linux - systemd service integration"
---

<p>openvpn3-systemd - OpenVPN 3 Linux - systemd service integration</p> <h2>SYNOPSIS</h2>
<pre><code>openvpn3-systemd [OPTIONS] CONFIG_PROFILE
openvpn3-systemd -h | --help</code></pre><h2>DESCRIPTION</h2>
<p>This is a helper script used by the <b>openvpn3-session@.service</b> unit file, which is responsible for running a single VPN session and retrieve log events and related signals to the session. These signals are also used to update systemd with the appropriate status.</p>
<p>Using the <b>openvpn3-session@.service</b> requires the VPN configuration profile to be imported in advance, using <b>openvpn3 config-import</b>, preferably as a persistent configuration to allow starting VPN sessions during boot.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h<b>,</b><b> --help</b></b></dt> 
<dd>Print usage and help details to the terminal</dd> 
<dt><b>--start</b></dt> 
<dd>Start a new VPN session with the given configuration profile name.</dd> 
<dt><b>--restart</b></dt> 
<dd>Restarts a currently running VPN session with the given configuration profile name.</dd> 
<dt><b>--stop</b></dt> 
<dd>Stops a currently running VPN session with the given configuration profile name.</dd> 
<dt><b>--log-level</b><i> LEVEL</i></dt> 
<dd>Sets the log verbosity for the log events. Valid values are <b>0</b> to <b>6</b>. The higher value, the more verbose the log events will be. Log level <b>6</b> will include all debug events. Default is <b>5</b>.</dd>
</dl><h2>EXAMPLE</h2>
<p>First a configuration profile is imported as a persistent profile:</p> 
<pre># openvpn3 config-import --persistent --name example --config client.ovpn
</pre>
<p>Start a VPN session via <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1):</p> 
<pre># systemctl start openvpn3-session@example
</pre>
<p>Check the logs for this session:</p> 
<pre># journalctl --since today --unit openvpn3-session@example
</pre>
<h2>KNOWN ISSUES</h2>
<p>Currently the <b>openvpn3-systemd</b> helper does not support configuration profiles requiring any type of user authentication outside of X.509 certificates.</p> <h2>SEE ALSO</h2>
<p><b>openvpn3-config-import</b>(1) <b>openvpn3-config-acl</b>(1) <b>openvpn3-linux</b>(7)</p>
