---
title: "systemd-oomd.service(8)"
name: "systemd-oomd-service"
section: "8"
letter: "s"
url: "/docs/linux/man/8-systemd-oomd-service/"
description: "systemd-oomd.service, systemd-oomd – A userspace out-of-memory (OOM) killer"
---

<p>systemd-oomd.service, systemd-oomd – A userspace out-of-memory (OOM) killer</p> <h2>SYNOPSIS</h2>
<p>systemd-oomd.service</p><p>/usr/lib/systemd/systemd-oomd</p><h2>DESCRIPTION</h2>
<p><b>systemd-oomd</b> is a system service that uses cgroups-v2 and pressure stall information (PSI) to monitor and take corrective action before an OOM occurs in the kernel space.</p>
<p>You can enable monitoring and actions on units by setting <i>ManagedOOMSwap=</i> and <i>ManagedOOMMemoryPressure=</i> in the unit configuration, see <b><a href="/docs/linux/man/5-systemd-resource-control/">systemd.resource-control</a></b>(5). <b>systemd-oomd</b> retrieves information about such units from <b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1) when it starts and watches for subsequent changes.</p>
<p>Cgroups of units with <i>ManagedOOMSwap=</i> or <i>ManagedOOMMemoryPressure=</i> set to <b>kill</b> will be monitored. <b>systemd-oomd</b> periodically polls PSI statistics for the system and those cgroups to decide when to take action. If the configured limits are exceeded, <b>systemd-oomd</b> will select a cgroup to terminate, and send <b>SIGKILL</b> to all processes in it. Note that only descendant cgroups are eligible candidates for killing; the unit with its property set to <b>kill</b> is not a candidate (unless one of its ancestors set their property to <b>kill</b>). Also only leaf cgroups and cgroups with memory.oom.group set to <b>1</b> are eligible candidates; see <i>OOMPolicy=</i> in <b><a href="/docs/linux/man/5-systemd-service/">systemd.service</a></b>(5).</p>
<p><b>oomctl</b>(1) can be used to list monitored cgroups and pressure information.</p>
<p>See <b>oomd.conf</b>(5) for more information about the configuration of this service.</p>
<p>See <b>org.freedesktop.oom1</b>(5) and <b><a href="/docs/linux/man/5-org-freedesktop-logcontrol1/">org.freedesktop.LogControl1</a></b>(5) for a description of the D-Bus API.</p> <h2>SYSTEM REQUIREMENTS AND CONFIGURATION</h2>
<p>The system must be running systemd with a full unified cgroup hierarchy for the expected cgroups-v2 features. Furthermore, memory accounting must be turned on for all units monitored by <b>systemd-oomd</b>. The easiest way to turn on memory accounting is by ensuring the value for <i>DefaultMemoryAccounting=</i> is set to <b>true</b> in <b><a href="/docs/linux/man/5-systemd-system-conf/">systemd-system.conf</a></b>(5).</p>
<p>The kernel must be compiled with PSI support. This is available in Linux 4.20 and above.</p>
<p>It is highly recommended for the system to have swap enabled for <b>systemd-oomd</b> to function optimally. With swap enabled, the system spends enough time swapping pages to let <b>systemd-oomd</b> react. Without swap, the system enters a livelocked state much more quickly and may prevent <b>systemd-oomd</b> from responding in a reasonable amount of time. See <b>&quot;In defence of swap: common misconceptions&quot;</b>[1] for more details on swap. Any swap-based actions on systems without swap will be ignored. While <b>systemd-oomd</b> can perform pressure-based actions on such a system, the pressure increases will be more abrupt and may require more tuning to get the desired thresholds and behavior.</p>
<p>Be aware that if you intend to enable monitoring and actions on user.slice, user-$UID.slice, or their ancestor cgroups, it is highly recommended that your programs be managed by the systemd user manager to prevent running too many processes under the same session scope (and thus avoid a situation where memory intensive tasks trigger <b>systemd-oomd</b> to kill everything under the cgroup). If you're using a desktop environment like GNOME or KDE, it already spawns many session components with the systemd user manager.</p> <h2>USAGE RECOMMENDATIONS</h2>
<p><i>ManagedOOMSwap=</i> works with the system-wide swap values, so setting it on the root slice -.slice, and allowing all descendant cgroups to be eligible candidates may make the most sense.</p>
<p><i>ManagedOOMMemoryPressure=</i> tends to work better on the cgroups below the root slice. For units which tend to have processes that are less latency sensitive (e.g. system.slice), a higher limit like the default of 60% may be acceptable, as those processes can usually ride out slowdowns caused by lack of memory without serious consequences. However, something like user@$UID.service may prefer a much lower value like 40%.</p> <h2>OPTIONS</h2>
<p><b>--dry-run</b></p>
<p>Do a dry run of <b>systemd-oomd</b>: when a kill is triggered, print it to the log instead of killing the cgroup.</p><p>Added in version 253.</p> <p><b>-h</b>, <b>--help</b></p>
<p>Print a short help text and exit.</p>
<p><b>--version</b></p>
<p>Print a short version string and exit.</p> <h2>SIGNALS</h2>
<p><b>SIGHUP</b></p>
<p>Upon reception of the <b>SIGHUP</b> process signal <b>systemd-oomd</b> will reload its configuration file.</p><p>Added in version 258.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-systemd/">systemd</a></b>(1), <b><a href="/docs/linux/man/5-systemd-system-conf/">systemd-system.conf</a></b>(5), <b><a href="/docs/linux/man/5-systemd-resource-control/">systemd.resource-control</a></b>(5), <b>oomd.conf</b>(5), <b>oomctl</b>(1), <b>org.freedesktop.oom1</b>(5)</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>&quot;In defence of swap: common misconceptions&quot;</dd>
</dl>
<p>https://chrisdown.name/2018/01/02/in-defence-of-swap.html</p>
