---
title: "netctl-auto(1)"
name: "netctl-auto"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netctl-auto/"
description: "netctl-auto – Control automatic selection of wireless netctl profiles"
---

<p>netctl-auto – Control automatic selection of wireless netctl profiles</p> <h2>SYNOPSIS</h2>
<p>netctl-auto {COMMAND} ...</p><p>netctl-auto [--help | --version]</p><h2>DESCRIPTION</h2>
<p><b>netctl-auto</b> may be used to control the automatic network profile selection offered by the <i>netctl-auto@.service</i> file. See <b>netctl.special</b>(7) for details about the service file.</p> <h2>OPTIONS</h2>
<p>The following commands are understood:</p>
<p><b>list</b></p>
<p>List all profiles which are currently available for automatic selection. Active profiles will be marked with a ‘*’, disabled profiles will be marked with a ‘!’.</p>
<p><b>switch-to [</b><b>PROFILE</b><b>]</b></p>
<p>Switch to the network profile specified on the command line. The specified profile will be enabled if necessary, the state of all other profiles is not changed. This command does not force <b>netctl-auto</b> to use the specified profile. If a disconnect occurs, <b>netctl-auto</b> may select an alternative profile.</p>
<p><b>is-active [</b><b>PROFILE</b><b>]</b></p>
<p>Check whether the network profile specified on the command line is active. Prints the current state.</p>
<p><b>enable [</b><b>PROFILE</b><b>]</b></p>
<p>Enable a previously disabled network profile for automatic selection. Every time the <b>netctl-auto</b> service is started, all available profiles are enabled by default.</p>
<p><b>disable [</b><b>PROFILE</b><b>]</b></p>
<p>Disable the specified profile for automatic selection. This will only take effect until the <b>netctl-auto</b> service is stopped. To permanently exclude a profile from automatic selection, use the <i>ExcludeAuto=yes</i> option in the profile.</p>
<p><b>enable-all</b></p>
<p>Enable all profiles for automatic selection.</p>
<p><b>disable-all</b></p>
<p>Disable all profiles for automatic selection.</p>
<p><b>is-enabled [</b><b>PROFILE</b><b>]</b></p>
<p>Check whether the specified profile is enabled for the <b>netctl-auto</b> service that is currently running. Prints the current enable status.</p>
<p><b>start [</b><b>INTERFACE</b><b>]</b></p>
<p>Start automatic profile selection on the specified interface.</p><p>This command should not be invoked directly, use the following command instead:</p>  <pre>    systemctl start netctl-auto@&lt;interface&gt;</pre> <p><b>stop [</b><b>INTERFACE</b><b>]</b></p>
<p>Stop automatic profile selection on the specified interface. This will disconnect the currently active profile on the interface.</p><p>This command should not be invoked directly, use the following command instead:</p>  <pre>    systemctl stop netctl-auto@&lt;interface&gt;</pre> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>ENVIRONMENT</h2>
<p><i>$NETCTL_DEBUG</i></p>
<p>If set to &quot;yes&quot;, debugging output is generated.</p> <h2>SEE ALSO</h2>
<p><b>netctl</b>(1), <b>netctl.profile</b>(5), <b>netctl.special</b>(7)</p>
