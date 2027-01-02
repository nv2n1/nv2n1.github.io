---
title: "netctl.special(7)"
name: "netctl-special"
section: "7"
letter: "n"
url: "/docs/linux/man/7-netctl-special/"
description: "netctl.special – Special netctl systemd units"
---

<p>netctl.special – Special netctl systemd units</p> <h2>SYNOPSIS</h2>
<pre><code>netctl.service, netctl-auto.service, netctl-ifplugd.service, netctl-wait-online.service</code></pre><h2>DESCRIPTION</h2>
<p>Bundled with netctl come a few systemd units that are not controlled through the netctl command. They can be used through the systemctl utility of systemd.</p> <h2>SPECIAL UNITS</h2>
<p>netctl.service</p>
<p>When started, this unit tries to start the profiles that were running when the unit was last stopped. In some cases, the interface a profile binds to might not be available yet, when <i>netctl.service</i> tries to bring a profile up. A simple, hackish, solution is to do:</p>
 <pre>echo &quot;[[ -t 0 ]] || sleep 3&quot; &gt; /etc/netctl/interfaces/&lt;interface&gt;
chmod 755 /etc/netctl/interfaces/&lt;interface&gt;</pre>  <pre>A more concise solution is to first enable a profile through netctl
and then disable it again through systemctl:</pre>  <pre>netctl enable &lt;profile&gt;
systemctl disable netctl@&lt;profile&gt;</pre>  <pre>This way the unit configuration file for the profile remains in
existence, while the profile is not enabled.</pre> <p>netctl-sleep.service</p>
<p>When enabled, this unit stores and stops the active network profiles before the machine is put to sleep. After the system is resumed, previously stored profiles are restarted.</p>
<p>netctl-auto@&lt;interface&gt;.service</p>
<p>This unit issues a scan on the interface it is used for and tries to start a profile for a network it finds. It is targeted at wireless interfaces. Profile specific values for <i>WPADriver</i> are ignored, but it is possible to specify <i>WPADriver=</i> in an interface hook (<i>/etc/netctl/interfaces/&lt;interface&gt;</i>).</p><p>Use <b>netctl-auto</b>(1) instead of <b>netctl(1)</b> to control the automatic profile selection when using this unit.</p> <p>netctl-ifplugd@&lt;interface&gt;.service</p>
<p>This unit starts ifplugd on the interface it is used for. It will try to start a netctl profile whenever a cable is plugged into the interface and stop the profile when the cable is unplugged. Note that this unit does not provide <i>network.target</i>.</p>
<p>netctl-wait-online.service</p>
<p>When activated, this unit waits for all enabled netctl profiles to come online. Enabling this unit causes <i>network-online.target</i> to only be reached once all enabled netctl profiles are fully connected. The maximum time, in seconds, to wait for profiles can be passed to this unit via <i>TIMEOUT_ONLINE=</i>. The default value is 120. If a timeout occurs, the service enters a failed state.</p> <h2>SEE ALSO</h2>
<p><b>netctl</b>(1), <b>netctl-auto</b>(1), <b>netctl.profile</b>(5)</p>
