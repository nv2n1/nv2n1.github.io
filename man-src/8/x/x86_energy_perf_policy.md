---
title: "x86_energy_perf_policy(8)"
name: "x86_energy_perf_policy"
section: "8"
letter: "x"
url: "/docs/linux/man/8-x86_energy_perf_policy/"
description: "x86_energy_perf_policy – Manage Energy vs. Performance Policy"
---

<p>x86_energy_perf_policy – Manage Energy vs. Performance Policy</p> <h2>SYNOPSIS</h2>
<pre><code>x86_energy_perf_policy [ options ] [ scope ] [field value]
scope: --cpu cpu-list | --pkg pkg-list
cpu-list, pkg-list: # | #,# | #-# | all
field: --all | --epb | --hwp-epp | --hwp-min | --hwp-max | --hwp-desired
other: (--force | --hwp-enable | --turbo-enable) value)
soc-slider: --soc-slider-balance # | --soc-slider-offset # | --platform-profile &lt;name&gt;
value: # | default | performance | balance-performance | balance-power | power</code></pre><h2>DESCRIPTION</h2>
<p><b>x86_energy_perf_policy</b> displays and updates energy-performance policy settings specific to Intel Architecture Processors. It summarizes settings available in standard Linux interfaces (eg. cpufreq), and also decodes underlying Model Specific Register (MSRs). While <b>x86_energy_perf_policy</b> can manage energy-performance policy using only MSR access, it prefers standard Linux kernel interfaces, when they are available.</p>
 <h2>BACKGROUND</h2>
<p>Policy in MSR_IA32_ENERGY_PERF_BIAS (EPB) may affect a wide range of hardware decisions, such as how aggressively the hardware enters and exits CPU idle states (C-states) and Processor Performance States (P-states). This policy hint does not replace explicit OS C-state and P-state selection. Rather, it tells the hardware how aggressively to implement those selections. Further, it allows the OS to influence energy/performance trade-offs where there is no software interface, such as in the opportunistic &quot;turbo-mode&quot; P-state range. Note that MSR_IA32_ENERGY_PERF_BIAS is defined per CPU, but some implementations share a single MSR among all CPUs in each processor package. On those systems, a write to EPB on one processor will be visible, and will have an effect, on all CPUs in the same processor package.</p>
<p>Hardware P-States (HWP) are effectively an expansion of hardware P-state control from the opportunistic turbo-mode P-state range to include the entire range of available P-states. On Broadwell Xeon, the initial HWP implementation, EPB influenced HWP. That influence was removed in subsequent generations, where it was moved to the Energy_Performance_Preference (EPP) field in a pair of dedicated MSRs -- MSR_IA32_HWP_REQUEST and MSR_IA32_HWP_REQUEST_PKG.</p>
<p>EPP is the most commonly managed knob in HWP mode, but MSR_IA32_HWP_REQUEST also allows the user to specify minimum-frequency for Quality-of-Service, and maximum-frequency for power-capping. MSR_IA32_HWP_REQUEST is defined per-CPU.</p>
<p>MSR_IA32_HWP_REQUEST_PKG has the same capability as MSR_IA32_HWP_REQUEST, but it can simultaneously set the default policy for all CPUs within a package. A bit in per-CPU MSR_IA32_HWP_REQUEST indicates whether it is over-ruled-by or exempt-from MSR_IA32_HWP_REQUEST_PKG.</p>
<p>MSR_HWP_CAPABILITIES shows the default values for the fields in MSR_IA32_HWP_REQUEST. It is displayed when no values are being written.</p>
 <h3>SCOPE OPTIONS</h3>
<p><b>-c, --cpu</b> Operate on the MSR_IA32_HWP_REQUEST for each CPU in a CPU-list. The CPU-list may be comma-separated CPU numbers, with dash for range or the string &quot;all&quot;. Eg. '--cpu 1,4,6-8' or '--cpu all'. When --cpu is used, <b>--hwp-use-pkg</b> is available, which specifies whether the per-cpu MSR_IA32_HWP_REQUEST should be over-ruled by MSR_IA32_HWP_REQUEST_PKG (1), or exempt from MSR_IA32_HWP_REQUEST_PKG (0).</p>
<p><b>-p, --pkg</b> Operate on the MSR_IA32_HWP_REQUEST_PKG for each package in the package-list. The list is a string of individual package numbers separated by commas, and or ranges of package numbers separated by a dash, or the string &quot;all&quot;. For example '--pkg 1,3' or '--pkg all'</p>
 <h3>VALUE OPTIONS</h3>
<p><i>normal | default</i> Set a policy with a normal balance between performance and energy efficiency. The processor will tolerate minor performance compromise for potentially significant energy savings. This is a reasonable default for most desktops and servers. &quot;default&quot; is a synonym for &quot;normal&quot;.</p>
<p><i>performance</i> Set a policy for maximum performance, accepting no performance sacrifice for the benefit of energy efficiency.</p>
<p><i>balance-performance</i> Set a policy with a high priority on performance, but allowing some performance loss to benefit energy efficiency.</p>
<p><i>balance-power</i> Set a policy where the performance and power are balanced. This is the default.</p>
<p><i>power</i> Set a policy where the processor can accept a measurable performance impact to maximize energy efficiency.</p>

<p>The following table shows the mapping from the value strings above to actual MSR values. This mapping is defined in the Linux-kernel header, msr-index.h.</p>

<pre>VALUE STRING      	EPB	EPP
performance       	0	0
balance-performance	4	128
normal, default		6	128
balance-power	 	8	192
power       		15	255</pre>
<p>For MSR_IA32_HWP_REQUEST performance fields (--hwp-min, --hwp-max, --hwp-desired), the value option is in units of 100 MHz, Eg. 12 signifies 1200 MHz.</p>
 <h3>FIELD OPTIONS</h3>
<p><b>-a, --all value-string</b> Sets all EPB and EPP and HWP limit fields to the value associated with the value-string. In addition, enables turbo-mode and HWP-mode, if they were previous disabled. Thus &quot;--all normal&quot; will set a system without cpufreq into a well known configuration.</p>
<p><b>-B, --epb</b> set EPB per-core or per-package. See value strings in the table above.</p>
<p><b>-d, --debug</b> debug increases verbosity. By default x86_energy_perf_policy is silent for updates, and verbose for read-only mode.</p>
<p><b>-P, --hwp-epp</b> set HWP.EPP per-core or per-package. See value strings in the table above.</p>
<p><b>-m, --hwp-min</b> request HWP to not go below the specified core/bus ratio. The &quot;default&quot; is the value found in IA32_HWP_CAPABILITIES.min.</p>
<p><b>-M, --hwp-max</b> request HWP not exceed a the specified core/bus ratio. The &quot;default&quot; is the value found in IA32_HWP_CAPABILITIES.max.</p>
<p><b>-D, --hwp-desired</b> request HWP 'desired' frequency. The &quot;normal&quot; setting is 0, which corresponds to 'full autonomous' HWP control. Non-zero performance values request a specific performance level on this processor, specified in multiples of 100 MHz.</p>
<p><b>-w, --hwp-window</b> specify integer number of microsec in the sliding window that HWP uses to maintain average frequency. This parameter is meaningful only when the &quot;desired&quot; field above is non-zero. Default is 0, allowing the HW to choose.</p> <h2>SOC SLIDER OPTIONS</h2>
<p>Note that the Platform Profile Name must be &quot;SoC Slider&quot;, and the Platform Profile must be &quot;balanced&quot; for the --soc-slider-balance and --soc-slider-offset options to take effect.</p>
<p><b>--soc-slider-balance #</b> write numeric value to the SoC Slider. Values range from 0 to 6. Lower values result in higher performance, and higher values improve energy efficiency. Actual values are model specific.</p>
<p><b>--soc-slider-offset #</b> write the numeric value to the Soc Slider Offset. The slider offset is the maximum value that software allows the SoC to autonomously add to the SoC Slider to improve energy efficiency. The value 0 prohibits the SoC from autonomously changing the slider.</p>
<p><b>--platform-profile &lt;name&gt;&quot;</b> set the platform profile to &lt;name&gt;. Available choices are in platform-profile-0/choices. The Soc Slider driver currently supports &quot;low-power&quot;, &quot;balanced&quot;, and &quot;performance&quot;.</p> <h2>OTHER OPTIONS</h2>
<p><b>-f, --force</b> writes the specified values without bounds checking.</p>
<p><b>-U, --hwp-use-pkg</b> (0 | 1), when used in conjunction with --cpu, indicates whether the per-CPU MSR_IA32_HWP_REQUEST should be overruled (1) or exempt (0) from per-Package MSR_IA32_HWP_REQUEST_PKG settings. The default is exempt.</p>
<p><b>-H, --hwp-enable</b> enable HardWare-P-state (HWP) mode. Once enabled, system RESET is required to disable HWP mode.</p>
<p><b>-t, --turbo-enable</b> enable (1) or disable (0) turbo mode.</p>
<p><b>-v, --version</b> print version and exit.</p>
<p>If no request to change policy is made, the default behavior is to read and display the current system state, including the default capabilities.</p> <h2>WARNING</h2>
<p>This utility writes directly to Model Specific Registers. There is no locking or coordination should this utility be used to modify HWP limit fields at the same time that intel_pstate's sysfs attributes access the same MSRs.</p>
<p>Note that --hwp-desired and --hwp-window are considered experimental. Future versions of Linux reserve the right to access these fields internally -- potentially conflicting with user-space access.</p> <h2>EXAMPLE</h2>
<pre># sudo x86_energy_perf_policy
cpu0: EPB 6
cpu0: HWP_REQ: min 6 max 35 des 0 epp 128 window 0x0 (0*10^0us) use_pkg 0
cpu0: HWP_CAP: low 1 eff 8 guar 27 high 35
cpu1: EPB 6
cpu1: HWP_REQ: min 6 max 35 des 0 epp 128 window 0x0 (0*10^0us) use_pkg 0
cpu1: HWP_CAP: low 1 eff 8 guar 27 high 35
cpu2: EPB 6
cpu2: HWP_REQ: min 6 max 35 des 0 epp 128 window 0x0 (0*10^0us) use_pkg 0
cpu2: HWP_CAP: low 1 eff 8 guar 27 high 35
cpu3: EPB 6
cpu3: HWP_REQ: min 6 max 35 des 0 epp 128 window 0x0 (0*10^0us) use_pkg 0
cpu3: HWP_CAP: low 1 eff 8 guar 27 high 35</pre> <h2>NOTES</h2>
<p><b>x86_energy_perf_policy</b> runs only as root.</p> <h2>FILES</h2>
<pre>EPB: /sys/devices/system/cpu/cpu*/power/energy_perf_bias
EPP: /sys/devices/system/cpu/cpu*/cpufreq/energy_performance_preference
MSR: /dev/cpu/*/msr
Platform Profile Name: /sys/class/platform-profile/platform-profile-0/name
Platform Profile: /sys/class/platform-profile/platform-profile-0/profile
SOC Slider Balanced: /sys/module/processor_thermal_soc_slider/parameters/slider_balance
SOC Slider Balanced Offset: /sys/module/processor_thermal_soc_slider/parameters/slider_offset</pre> <h2>SEE ALSO</h2>
<pre>msr(4)
Intel(R) 64 and IA-32 Architectures Software Developer's Manual</pre> <h2>AUTHORS</h2>
<pre>Len Brown</pre>
