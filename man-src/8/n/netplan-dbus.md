---
title: "netplan-dbus(8)"
name: "netplan-dbus"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netplan-dbus/"
description: "netplan-dbus – daemon to access Netplan functionality via a D-Bus API"
---

<p>netplan-dbus – daemon to access Netplan functionality via a D-Bus API</p> <h2>SYNOPSIS</h2>
<pre><code>netplan-dbus</code></pre><h2>DESCRIPTION</h2>
<p><b></b><b>netplan-dbus</b><b></b> is a D-Bus daemon, providing io.netplan.Netplan on the system bus. The /io/netplan/Netplan object provides an io.netplan.Netplan interface, offering the following methods:</p>
<ul> <li>Apply() -&gt; b: calls netplan apply and returns a success or failure status.</li> <li>Generate() -&gt; b: calls netplan generate and returns a success or failure status.</li> <li>Info() -&gt; a(sv): returns a dictionary &quot;Features -&gt; as&quot;, containing an array of all available feature flags.</li> <li>Config() -&gt; o: prepares a new configuration object as /io/netplan/Netplan/config/&lt;ID&gt;, by copying the current state from /{etc,run,lib}/netplan/*.yaml.</li>
</ul>
<p>The /io/netplan/Netplan/config/&lt;ID&gt; objects provide a io.netplan.Netplan.Config interface, offering the following methods:</p>
<ul> <li>Get() -&gt; s: calls netplan get --root-dir=/run/netplan/config-ID all and returns the merged YAML configuration of the the given configuration object's state</li> <li>Set(s:CONFIG_DELTA, s:ORIGIN_HINT) -&gt; b: calls netplan set --root-dir=/run/netplan/config-ID --origin-hint=ORIGIN_HINT CONFIG_DELTA</li>
</ul> <p>CONFIG_DELTA can be something like: network.ethernets.eth0.dhcp4=true and ORIGIN_HINT can be something like: 70-snapd (it will then write the configuration to 70-snapd.yaml). Once Set() is called on a configuration object, all other current and future configuration objects are being invalidated and cannot Set() or Try()/Apply() anymore, due to this pending dirty state. After the dirty configuration object is rejected via Cancel(), the other configuration objects are valid again. If the dirty configuration object is accepted via Apply(), newly created configuration objects will be valid, while the older states will stay invalid.</p> <ul> <li>Try(u:TIMEOUT_SEC) -&gt; b: replaces the main Netplan configuration with this configuration object's state and calls netplan try --timeout=TIMEOUT_SEC.</li> <li>Cancel() -&gt; b: rejects a currently running Try() attempt on this configuration object and/or discards the configuration object.</li> <li>Apply() -&gt; b: replaces the main Netplan configuration with this configuration object's state and calls netplan apply.</li>
</ul>
<p>For information about the Apply()/Try()/Get()/Set() functionality, see <b></b><b>netplan-apply</b><b></b>(8)/<b></b><b>netplan-try</b><b></b>(8)/<b></b><b>netplan-get</b><b></b>(8)/<b></b><b>netplan-set</b><b></b>(8) accordingly. For details of the configuration file format, see <b></b><b>netplan</b><b></b>(5).</p> <h2>SEE ALSO</h2>
<p><b></b><b>netplan</b><b></b>(5), <b></b><b>netplan-apply</b><b></b>(8), <b></b><b>netplan-try</b><b></b>(8), <b></b><b>netplan-get</b><b></b>(8), <b></b><b>netplan-set</b><b></b>(8)</p> <h2>AUTHORS</h2>
<p>Lukas Märdian (<a href="mailto:lukas.maerdian@canonical.com">lukas.maerdian@canonical.com</a>).</p>
