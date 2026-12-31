---
title: "rpm-plugin-systemd-inhibit(8)"
name: "rpm-plugin-systemd-inhibit"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rpm-plugin-systemd-inhibit/"
description: "rpm-plugin-systemd-inhibit – Plugin for the RPM Package Manager"
---

<p>rpm-plugin-systemd-inhibit – Plugin for the RPM Package Manager</p> <h2>DESCRIPTION</h2>
<p>This plugin for RPM prevents the system to enter shutdown, sleep or idle mode while there is a rpm transaction running to prevent system corruption that can occur if the transaction is interrupted by a reboot.</p>
<p>This is achieved by using the inhibit DBUS interface of <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1). The call is roughly equivalent to executing</p>
<p><b>systemd-inhibit --mode=block --what=idle:sleep:shutdown --who=RPM --why=&quot;Transaction running&quot;</b></p>
<p>See <b><a href="/docs/linux/man/1-systemd-inhibit/">systemd-inhibit</a></b>(1) for the details of this mechanism.</p>
<p>It is strongly advised to have the plugin installed on all systemd based systems.</p> <h2>PREREQUISITES</h2>
<p>For the plugin to work systemd has to be used as init system and the DBUS system bus must be available. If the plugin cannot access the interface it gives a warning but does not stop the transaction.</p> <h2>CONFIGURATION</h2>
<p>There are currently no options for this plugin in particular. See <b>rpm-plugins</b>(8) on how to control plugins in general.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd-inhibit/">systemd-inhibit</a></b>(1), <b><a href="/docs/linux/man/8-rpm/">rpm</a></b>(8), <b>rpm-plugins</b>(8)</p>
