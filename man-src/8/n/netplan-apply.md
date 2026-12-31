---
title: "netplan-apply(8)"
name: "netplan-apply"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-apply/"
description: "netplan-apply – apply configuration from Netplan YAML files to a running system"
---

<p>netplan-apply – apply configuration from Netplan YAML files to a running system</p> <h2>SYNOPSIS</h2>
<p>netplan [--debug] apply -h|--help</p><p>netplan [--debug] apply</p><h2>DESCRIPTION</h2>
<p><b></b><b>netplan apply</b><b></b> applies the current Netplan configuration to a running system.</p>
<p>The process works as follows:</p>
<dl> 
<dt>1.</dt> 
<dd>The back-end configuration is generated from Netplan YAML files.</dd> 
<dt>2.</dt> 
<dd>The appropriate back ends (<b></b><b>systemd-networkd</b><b></b>(8) or <b></b><b>NetworkManager</b><b></b>(8)) are invoked to bring up configured interfaces.</dd> 
<dt>3.</dt> 
<dd><b></b><b>netplan apply</b><b></b> iterates through interfaces that are still down, unbinding them from their drivers and rebinding them. This gives <b></b><b>udev</b><b></b>(7) renaming rules the opportunity to run.</dd> 
<dt>4.</dt> 
<dd>If any devices have been rebound, the appropriate back ends are re-invoked in case more matches can be done.</dd>
</dl>
<p>For information about the generation step, see <b></b><b>netplan-generate</b><b></b>(8). For details of the configuration file format, see <b></b><b>netplan</b><b></b>(5).</p> <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>Print basic help.</dd> 
<dt>--debug</dt> 
<dd>Print debugging output during the process.</dd>
</dl> <h2>KNOWN ISSUES</h2>
<p><b></b><b>netplan apply</b><b></b> will not remove virtual devices such as bridges and bonds that have been created, even if they are no longer described in the Netplan configuration. That is due to the fact that Netplan operates statelessly and is not aware of the previously defined virtual devices.</p>
<p>This can be resolved by manually removing the virtual device (for example ip link delete dev bond0) and then running netplan apply, by rebooting, or by creating a temporary backup of the YAML state in /etc/netplan before modifying the configuration and passing this state to Netplan (e.g. mkdir -p /tmp/netplan_state_backup/etc &amp;&amp; cp -r /etc/netplan /tmp/netplan_state_backup/etc/ then running netplan apply --state /tmp/netplan_state_backup).</p> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-generate</b><b></b>(8), <b></b><b>netplan-try</b><b></b>(8), <b></b><b>udev</b><b></b>(7), <b></b><b>systemd-networkd.service</b><b></b>(8), <b></b><b>NetworkManager</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Daniel Axtens (<a href="mailto:daniel.axtens@canonical.com">daniel.axtens@canonical.com</a>).</p>
