---
title: "networkd-dispatcher(8)"
name: "networkd-dispatcher"
section: "8"
letter: "n"
url: "/docs/linux/man/8-networkd-dispatcher/"
description: "networkd-dispatcher – Dispatcher service for systemd-networkd connection status changes"
---

<p>networkd-dispatcher – Dispatcher service for systemd-networkd connection status changes</p> <h2>SYNOPSIS</h2>
<pre><code>networkd-dispatcher [-h] [-S SCRIPT_DIR] [-T] [-v] [-q]</code></pre><h2>DESCRIPTION</h2>
<p>Dispatcher daemon for systemd-networkd connection status changes. This daemon is similar to NetworkManager-dispatcher, but is much more limited in the types of events it supports due to the limited nature of <i><a href="/docs/linux/man/8-systemd-networkd/">systemd-networkd</a>(8)</i>.</p>
<p>Desired actions (scripts) are placed into directories that reflect systemd-networkd operational states under <i>SCRIPT_DIR</i> and are executed when the daemon receives the relevant event from systemd-networkd.</p>
<p>The daemon listens for signals from systemd-networkd over dbus, so it should be very light on resources (e.g. no polling). It is meant to be run as a system-wide daemon (as root). This allows it to be used for tasks such as starting a VPN after a connection is established.</p> <h2>OPTIONS</h2>
<p><b>-h, --help</b></p>
<p>Print command-line syntax and program options to stdout.</p>
<p><b>-S, --script-dir=</b><b></b><i>SCRIPT_DIR</i></p>
<p>Location under which to look for scripts. Like the <i>PATH</i> environment variable, this may contain multiple directories separated by : and in case multiple directories have scripts with the same name, the earliest directory wins. Defaults to /etc/networkd-dispatcher:/usr/lib/networkd-dispatcher.</p>
<p><b>-T, --run-startup-triggers</b></p>
<p>Generate events reflecting preexisting state and behavior on startup. This can be used to ensure that triggers are belatedly run even if networkd-dispatcher is invoked after systemd-networkd has already started an interface.</p>
<p><b>-v, --verbose</b></p>
<p>Increase verbosity by one level. The default level is <i>WARNING</i>. Each use of <i>-v</i> will increment the log level (towards <i>INFO</i> or <i>DEBUG</i>), and each use of <i>-q</i> will decrement it (towards <i>ERROR</i> or <i>CRITICAL</i>).</p>
<p><b>-q, --quiet</b></p>
<p>Decrease verbosity by one level.</p> <h2>CONFIGURATION FILES</h2>
<p>The systemd service reads <i>/etc/default/networkd-dispatcher</i> as an environment file for additional daemon arguments.</p>
<p>The scripts to be run on network changes are in subdirectories <i>routable.d/</i>, <i>dormant.d/</i>, <i>no-carrier.d/</i>, <i>off.d/</i>, <i>carrier.d/</i>, <i>degraded.d/</i>, <i>configured.d/</i>, <i>configuring.d/</i> inside <i>SCRIPT_DIR</i>. The default value for <i>SCRIPT_DIR</i> is <i>/etc/networkd-dispatcher:/usr/lib/networkd-dispatcher</i>.</p>
<p>For information about the network operational states exposed by systemd, see <a href="/docs/linux/man/1-networkctl/">networkctl</a>(1).</p> <h2>ENVIRONMENT</h2>
<p>Scripts are executed with some environment variables set. Some of these variables may not be set or may be set to an empty value, dependent upon the type of event. These can be used by scripts to conditionally take action based on a specific interface, state, etc.</p>

<p>•<b>IFACE</b> - interface that triggered the event</p>

<p>•<b>STATE</b> - The destination state change for which a script is currently being invoked. May be any of the values listed as valid for AdministrativeState or OperationalState.</p>

<p>•<b>ESSID</b> - for wlan connections, the ESSID the device is connected to</p>

<p>•<b>ADDR</b> - the ipv4 address of the device</p>

<p>•<b>IP_ADDRS</b> - space-delimited string of ipv4 address(es) assigned to the device (see note below)</p>

<p>•<b>IP6_ADDRS</b> - space-delimited string of ipv6 address(es) assigned to the device (see note below)</p>

<p>•<b>AdministrativeState</b> - One of pending, configuring, configured, unmanaged, failed or linger.</p>

<p>•<b>OperationalState</b> - One of off, no-carrier, dormant, carrier, degraded, routable, configuring, or configured. For more information about the network operational states exposed by systemd, see the networkctl manpage (man networkctl).</p> <h2>RESOURCES</h2>
<p>GitLab: https://gitlab.com/craftyguy/networkd-dispatcher</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-systemd-networkd/">systemd-networkd</a>(8), <a href="/docs/linux/man/1-networkctl/">networkctl</a>(1)</p>
