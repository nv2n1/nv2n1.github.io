---
title: "systemd-sleep(8)"
name: "systemd-sleep"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-sleep/"
description: "systemd-suspend.service, systemd-hibernate.service, systemd-hybrid-sleep.service, systemd-suspend-then-hibernate.service, systemd-sleep – System sleep state logic"
---

<p>systemd-suspend.service, systemd-hibernate.service, systemd-hybrid-sleep.service, systemd-suspend-then-hibernate.service, systemd-sleep – System sleep state logic</p> <h2>SYNOPSIS</h2>
<p>systemd-suspend.service</p><p>systemd-hibernate.service</p><p>systemd-hybrid-sleep.service</p><p>systemd-suspend-then-hibernate.service</p><p>/usr/lib/systemd/system-sleep</p><h2>DESCRIPTION</h2>
<p>systemd-suspend.service is a system service that is pulled in by suspend.target and is responsible for the actual system suspend. Similarly, systemd-hibernate.service is pulled in by hibernate.target to execute the actual hibernation. Finally, systemd-hybrid-sleep.service is pulled in by hybrid-sleep.target to execute hybrid hibernation with system suspend and pulled in by suspend-then-hibernate.target to execute system suspend with a timeout that will activate hibernate later.</p>
<p>Immediately before entering system suspend and/or hibernation systemd-suspend.service (and the other mentioned units, respectively) will run all executables in /usr/lib/systemd/system-sleep/ and pass two arguments to them. The first argument will be &quot;pre&quot;, the second either &quot;suspend&quot;, &quot;hibernate&quot;, &quot;hybrid-sleep&quot;, or &quot;suspend-then-hibernate&quot; depending on the chosen action. An environment variable called &quot;SYSTEMD_SLEEP_ACTION&quot; will be set and contain the sleep action that is processing. This is primarily helpful for &quot;suspend-then-hibernate&quot; where the value of the variable will be &quot;suspend&quot;, &quot;hibernate&quot;, or &quot;suspend-after-failed-hibernate&quot; in cases where hibernation has failed. Immediately after leaving system suspend and/or hibernation the same executables are run, but the first argument is now &quot;post&quot;. All executables in this directory are executed in parallel, and execution of the action is not continued until all executables have finished. Note that user.slice will be frozen while the executables are running, so they should not attempt to communicate with any user services expecting a reply.</p>
<p>Note that scripts or binaries dropped in /usr/lib/systemd/system-sleep/ are intended for local use only and should be considered hacks. If applications want to react to system suspend/hibernation and resume, they should rather use the <b>Inhibitor Locks</b>[1].</p>
<p>Note that systemd-suspend.service, systemd-hibernate.service, systemd-hybrid-sleep.service, and systemd-suspend-then-hibernate.service should never be executed directly. Instead, trigger system sleep with a command such as <b>systemctl suspend</b> or <b>systemctl hibernate</b>.</p>
<p>Internally, this service will echo a string like &quot;mem&quot; into /sys/power/state, to trigger the actual system suspend. What exactly is written where can be configured in the [Sleep] section of /etc/systemd/sleep.conf or a sleep.conf.d file. See <b>systemd-sleep.conf</b>(5).</p>
<p>Note that by default these services freeze user.slice while they run. This prevents the execution of any process in any of the user sessions while the system is entering into and resuming from sleep. Thus, this prevents the hooks in /usr/lib/systemd/system-sleep/, or any other process for that matter, from communicating with any user session process during sleep.</p> <h2>OPTIONS</h2>
<p><b>systemd-sleep</b> understands the following commands:</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p>
<p><b>suspend</b>, <b>hibernate</b>, <b>suspend-then-hibernate</b>, <b>hybrid-sleep</b></p>
<p>Suspend, hibernate, suspend then hibernate, or put the system to hybrid sleep.</p><p>Added in version 203.</p> <h2>SEE ALSO</h2>
<p><b>systemd-sleep.conf</b>(5), <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/1-systemctl/">systemctl</a></b>(1), <b>systemd.special</b>(7), <b>systemd-halt.service</b>(8)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Inhibitor Locks</dd>
</dl>
<p>https://systemd.io/INHIBITOR_LOCKS</p>
