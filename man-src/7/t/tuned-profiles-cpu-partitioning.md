---
title: "tuned-profiles-cpu-partitioning(7)"
name: "tuned-profiles-cpu-partitioning"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles-cpu-partitioning/"
description: "tuned-profiles-cpu-partitioning – Partition CPUs into isolated and housekeeping."
---

<p>tuned-profiles-cpu-partitioning – Partition CPUs into isolated and housekeeping.</p>
 <h2>DESCRIPTION</h2>
<p>The cpu-partitioning* profiles partition the system CPUs into isolated and housekeeping CPUs. These profiles are intended for latency-sensitive workloads.</p>
<p>An isolated CPU incurs reduced jitter and reduced interruptions by the kernel. This is achieved by clearing the CPU from user-space processes, movable kernel threads, interruption handlers, kernel timers, etc. The only fixed source of interruptions is the 1Hz tick maintained by the kernel to keep CPU usage statistics. Otherwise, the incurred jitter and interruptions, if any, depend on the kernel services used by the thread running on the isolated CPU. Threads that run a busy loop without doing system calls, such as user-space drivers that access the hardware directly, are only expected to be interrupted once a second by the 1Hz tick.</p>
<p>A housekeeping CPU is the opposite of an isolated CPU. Housekeeping CPUs run all daemons, shell processes, kernel threads, interruption handlers and work that can be dispatched from isolated CPUs such as disk I/O, RCU work, timers, etc.</p>
 <h2>PROFILES</h2>
<p>The following profiles are provided:</p>

<dl> 
<dt><b>cpu-partitioning</b></dt> 
<dd>Profile partitioning the system CPUs into isolated and housekeeping CPUs.  </dd> 
<dt><b>cpu-partitioning-powersave</b></dt> 
<dd>Profile similar to the cpu-partitioning profile, but with more flexibility on the C-states configuration.  </dd>
</dl> <h2>CONFIGURATION</h2>
<p>The cpu-partitioning profile is configured by editing the <i>/etc/tuned/cpu-partitioning-variables.conf</i> file. There are two configuration options:</p>

<dl> 
<dt><b>isolated_cores=&lt;CPU-LIST&gt;</b></dt> 
<dd>List of CPUs to isolate. This option is mandatory. Any CPUs not in this list is automatically considered a housekeeping CPU.</dd> 
<dt><b>no_balance_cores=&lt;CPU-LIST&gt;</b></dt> 
<dd>List of CPUs not be considered by the kernel when doing system wide process load-balancing. Usually, this list should be the same as isolated_cores=. This option is optional.  </dd>
</dl>
<p>The cpu-partitioning-powersave profile is configured by editing the <i>/etc/tuned/cpu-partitioning-powersave-variables.conf</i> file. It supports the same options as the cpu-partitioning profile and one additional option:</p>

<dl> 
<dt><b>max_power_state=&lt;MAX_CSTATE&gt;</b></dt> 
<dd>Maximum c-state the cores are allowed to enter. Can be expressed as it's name (C1E) or minimum wake-up latency, in micro-seconds. This parameter is provided as-is to `force_latency`. Default is set to &quot;cstate.name:C1|10&quot; to behave as cpu-partitioning profile.  </dd>
</dl> <h2>IMPORTANT NOTES</h2>
<ul> <li>The system should be rebooted after applying the cpu-partitioning* profiles for the first time or changing its configuration</li> <li>The cpu-partitioning* profiles can be used in bare-metal and virtual machines</li> <li>When using the cpu-partitioning* profiles in bare-metal, it is strongly recommended to &quot;mask&quot; the ksm and ksmtuned services in systemd (if they are installed). This can be done with the following command: <p> <br/> # systemctl mask ksm ksmtuned</p> </li> <li>The cpu-partitioning* profiles do not use the kernel's isolcpus= feature</li> <li>On a NUMA system, it is recommended to have at least one housekeeping CPU per NUMA node</li> <li>The cpu-partitioning* profiles do not support isolating the L3 cache. This means that a housekeeping CPU can still thrash cache entries pertaining to isolated CPUs. It is recommended to use cache isolation technologies to remedy this problem, such as Intel's Cache Allocation Technology</li> <li>Whether or not the kernel is going to be able to deactivate the tick on isolated CPUs depend on a few factors concerning the running thread behavior. Please, consult the nohz_full documentation in the kernel to learn more</li> <li>The Linux real-time project has put together a document on the best practices for writing real-time applications. Even though the cpu-partitioning* profiles do not guarantee real-time response time, much of the techniques for writing real-time applications also apply for applications intended to run under the cpu-partitioning* profiles. Please, refer to this document at <i>https://rt.wiki.kernel.org</i>  </li>
</ul> <h2>FILES</h2>
<pre><i>/etc/tuned/cpu-partitioning-variables.conf</i>
<i>/etc/tuned/cpu-partitioning-powersave-variables.conf</i>
<i>/etc/tuned/tuned-main.conf</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles/">tuned-profiles</a></b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-sap-hana</b>(7) <b>tuned-profiles-mssql</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7) <b>tuned-profiles-spectrumscale-ece</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;
Luiz Capitulino &lt;lcapitulino@redhat.com&gt;
Andrew Theurer &lt;atheurer@redhat.com&gt;</pre>
