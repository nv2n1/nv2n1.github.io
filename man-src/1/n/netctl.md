---
title: "netctl(1)"
name: "netctl"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netctl/"
description: "netctl – Control the netctl network profile manager"
---

<p>netctl – Control the netctl network profile manager</p> <h2>SYNOPSIS</h2>
<p>netctl {COMMAND} [PROFILE]</p><p>netctl [--help | --version]</p><h2>DESCRIPTION</h2>
<p><b>netctl</b> may be used to introspect and control the state of the systemd services for the network profile manager.</p> <h2>OPTIONS</h2>
<p>The following commands are understood:</p>
<p><b>list</b></p>
<p>List all available profiles. Online profiles will be marked with a ‘*’, otherwise active profiles will be marked with a ‘+’.</p>
<p><b>store</b></p>
<p>Saves which profiles are currently active.</p>
<p><b>restore</b></p>
<p>Loads the profiles that were active during the last invocation of ‘<b>store</b>’.</p>
<p><b>stop-all</b></p>
<p>Stops all active network profiles.</p>
<p><b>start [</b><b>PROFILE</b><b>]</b></p>
<p>Start the network profile specified on the command line.</p>
<p><b>stop [</b><b>PROFILE</b><b>]</b></p>
<p>Stop the network profile specified on the command line.</p>
<p><b>restart [</b><b>PROFILE</b><b>]</b></p>
<p>Restart the network profile specified on the command line. If it is not started yet, it will be started.</p>
<p><b>switch-to [</b><b>PROFILE</b><b>]</b></p>
<p>Starts the network profile specified on the command line after stopping all profiles that refer to the same interface.</p>
<p><b>is-active [</b><b>PROFILE</b><b>]</b></p>
<p>Check whether the network profile specified on the command line is active. Prints the current state.</p>
<p><b>status [</b><b>PROFILE</b><b>]</b></p>
<p>Show terse runtime status information about a profile, followed by its most recent log data from the journal.</p>
<p><b>enable [</b><b>PROFILE</b><b>]</b></p>
<p>Enable the systemd unit for the profile specified. This will create a unit configuration file. If the file already exists, the command fails. No other profiles than the one specified will be enabled. Changes to the general options in a profile specification will not propagate to the unit configuration file automatically. After such changes, it is necessary to ‘<b>reenable</b>’ the profile.</p>
<p><b>disable [</b><b>PROFILE</b><b>]</b></p>
<p>Disable the systemd unit for the profile specified. This will remove the file created by ‘<b>enable</b>’ even if it was customized, so be careful.</p>
<p><b>reenable [</b><b>PROFILE</b><b>]</b></p>
<p>Reenable the systemd unit for the profile specified. This is effectively a combination of ‘<b>disable</b>’ and ‘<b>enable</b>’.</p>
<p><b>is-enabled [</b><b>PROFILE</b><b>]</b></p>
<p>Check whether the systemd unit for the specified profile is enabled. Prints the current enable status.</p>
<p><b>edit [</b><b>PROFILE</b><b>]</b></p>
<p>Open the file of the specified profile in an editor. This does not reenable, restart, or verify any profiles.</p>
<p><b>verify [</b><b>PROFILE</b><b>]</b></p>
<p>Check the file of the specified profile for syntax errors. If no errors are found, no output is produced.</p>
<p><b>wait-online [</b><b>PROFILE</b><b>]</b></p>
<p>Wait until the interface of the profile has a routable IP address of some kind.</p> <h2>EXIT STATUS</h2>
<p>On success 0 is returned, a non-zero failure code otherwise.</p> <h2>ENVIRONMENT</h2>
<p><i>$NETCTL_DEBUG</i></p>
<p>If set to &quot;yes&quot;, debugging output is generated.</p><p>The value of this variable is independent of the value of the variable with the same name in profiles.</p> <p><i>$NETCTL_STATE_FILE</i></p>
<p>The location of the state file. Defaults to <i>/var/lib/netctl/netctl.state</i>.</p> <h2>SEE ALSO</h2>
<p><b>netctl-auto</b>(1), <b>netctl.profile</b>(5), <b>netctl.special</b>(7), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1)</p>
