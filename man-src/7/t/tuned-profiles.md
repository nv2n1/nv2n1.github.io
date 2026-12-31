---
title: "tuned-profiles(7)"
name: "tuned-profiles"
section: "7"
letter: "t"
url: "/docs/linux/man/7-tuned-profiles/"
description: "tuned-profiles – description of basic TuneD profiles"
---

<p>tuned-profiles – description of basic TuneD profiles</p>
 <h2>DESCRIPTION</h2>
<p>These are the base profiles which are mostly shipped in the base tuned package. They are targeted to various goals. Mostly they provide performance optimizations but there are also profiles targeted to low power consumption, low latency and others. You can mostly deduce the purpose of the profile by its name or you can see full description below.</p>
<p>The profiles are stored in subdirectories below <i>/usr/lib/tuned/profiles/</i>. If you need to customize the profiles, you can copy them to <i>/etc/tuned/profiles/</i> and modify them as you need. When loading profiles with the same name, <i>/etc/tuned/profiles/</i> takes precedence. In such case you will not lose your customized profiles between TuneD updates.</p>
<p>The power saving profiles contain settings that are typically not enabled by default as they will noticeably impact the latency/performance of your system as opposed to the power saving mechanisms that are enabled by default. On the other hand the performance profiles disable the additional power saving mechanisms of TuneD as they would negatively impact throughput or latency.</p>
 <h2>PROFILES</h2>
<p>At the moment we're providing the following pre-defined profiles:</p>

<dl> 
<dt><b>balanced</b></dt> 
<dd>It is the default profile. It provides balanced power saving and performance. At the moment it enables CPU and disk plugins of TuneD and it makes sure the conservative governor is active (if supported by the current cpufreq driver). It enables ALPM power saving for SATA host adapters and sets the link power management policy to medium_power. It also sets the CPU energy performance bias to normal. It also enables AC97 audio power saving or (it depends on your system) HDA-Intel power savings with 10 seconds timeout. In case your system contains supported Radeon graphics card (with enabled KMS) it configures it to automatic power saving.  </dd> 
<dt><b>balanced-battery</b></dt> 
<dd>Profile mainly used by tuned-ppd if balanced profile is requested and machine runs on battery. It's based on the balanced profile. It additionaly sets energy_performance_preference to balance_power, enables amd-pstate core performance boost, and enables video panel_power_savings.  </dd> 
<dt><b>powersave</b></dt> 
<dd>Maximal power saving, at the moment it enables USB autosuspend (in case environment variable USB_AUTOSUSPEND is set to 1), enables ALPM power saving for SATA host adapters and sets the link power management policy to min_power. It also enables WiFi power saving and makes sure the ondemand governor is active (if supported by the current cpufreq driver). It sets the CPU energy performance bias to powersave. It also enables AC97 audio power saving or (it depends on your system) HDA-Intel power savings (with 10 seconds timeout). In case your system contains supported Radeon graphics card (with enabled KMS) it configures it to automatic power saving. On Asus Eee PCs dynamic Super Hybrid Engine is enabled.  </dd> 
<dt><b>throughput-performance</b></dt> 
<dd>Profile for typical throughput performance tuning. Disables power saving mechanisms and enables sysctl settings that improve the throughput performance of your disk and network IO. CPU governor is set to performance and CPU energy performance bias is set to performance. Disk readahead values are increased.  </dd> 
<dt><b>accelerator-performance</b></dt> 
<dd>This profile contains the same tuning as the throughput-performance profile. Additionally, it locks the CPU to low C states so that the latency is less than 100us. This improves the performance of certain accelerators, such as GPUs.  </dd> 
<dt><b>latency-performance</b></dt> 
<dd>Profile for low latency performance tuning. Disables power saving mechanisms. CPU governor is set to performance and locked to the low C states (by PM QoS). CPU energy performance bias to performance.  </dd> 
<dt><b>network-throughput</b></dt> 
<dd>Profile for throughput network tuning. It is based on the throughput-performance profile. It additionally increases kernel network buffers.  </dd> 
<dt><b>network-latency</b></dt> 
<dd>Profile for low latency network tuning. It is based on the latency-performance profile. It additionally disables transparent hugepages, NUMA balancing and tunes several other network related sysctl parameters.  </dd> 
<dt><b>desktop</b></dt> 
<dd>Profile optimized for desktops based on balanced profile. It additionally enables scheduler autogroups for better response of interactive applications.  </dd> 
<dt><b>hpc-compute</b></dt> 
<dd>Profile optimized for high-performance computing. It is based on the latency-performance profile.  </dd> 
<dt><b>virtual-guest</b></dt> 
<dd>Profile optimized for virtual guests based on throughput-performance profile. It additionally decreases virtual memory swappiness and increases dirty_ratio settings.  </dd> 
<dt><b>virtual-host</b></dt> 
<dd>Profile optimized for virtual hosts based on throughput-performance profile. It additionally enables more aggressive writeback of dirty pages.  </dd> 
<dt><b>intel-sst</b></dt> 
<dd>Profile optimized for systems with user-defined Intel Speed Select Technology configurations. This profile is intended to be used as an overlay on other profiles (e.g. cpu-partitioning profile), example: <b>tuned-adm profile cpu-partitioning intel-sst</b>  </dd> 
<dt><b>optimize-serial-console</b></dt> 
<dd>Profile which tunes down I/O activity to the serial console by reducing the printk value. This should make the serial console more responsive. This profile is intended to be used as an overlay on other profiles (e.g. throughput-performance profile), example: <b>tuned-adm profile throughput-performance optimize-serial-console</b>  </dd> 
<dt><b>aws</b></dt> 
<dd>Profile optimized for AWS EC2 instances. It is based on the throughput-performance profile.  </dd>
</dl> <h2>FILES</h2>
<pre><i>/etc/tuned/profiles/*</i>
<i>/usr/lib/tuned/profiles/*</i>
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-tuned/">tuned</a></b>(8) <b><a href="/docs/linux/man/8-tuned-adm/">tuned-adm</a></b>(8) <b><a href="/docs/linux/man/7-tuned-profiles-atomic/">tuned-profiles-atomic</a></b>(7) <b>tuned-profiles-sap</b>(7) <b>tuned-profiles-sap-hana</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-oracle/">tuned-profiles-oracle</a></b>(7) <b>tuned-profiles-realtime</b>(7) <b>tuned-profiles-nfv-host</b>(7) <b>tuned-profiles-nfv-guest</b>(7) <b>tuned-profiles-cpu-partitioning</b>(7) <b><a href="/docs/linux/man/7-tuned-profiles-compat/">tuned-profiles-compat</a></b>(7) <b>tuned-profiles-postgresql</b>(7) <b>tuned-profiles-openshift</b>(7)</p> <h2>AUTHOR</h2>
<pre>Jaroslav Škarvada &lt;jskarvad@redhat.com&gt;
Jan Kaluža &lt;jkaluza@redhat.com&gt;
Jan Včelák &lt;jvcelak@redhat.com&gt;
Marcela Mašláňová &lt;mmaslano@redhat.com&gt;
Phil Knirsch &lt;pknirsch@redhat.com&gt;</pre>
