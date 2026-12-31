---
title: "turbostat(8)"
name: "turbostat"
section: "8"
letter: "t"
url: "/docs/linux/man/8-turbostat/"
description: "turbostat – Report processor frequency and idle statistics"
---

<p>turbostat – Report processor frequency and idle statistics</p> <h2>SYNOPSIS</h2>
<pre><code>turbostat [Options] command
turbostat [Options] [--interval seconds]</code></pre><h2>DESCRIPTION</h2>
<p><b>turbostat </b> reports processor topology, frequency, idle power-state statistics, temperature and power on X86 processors. There are two ways to invoke turbostat. The first method is to supply a <b>command</b>, which is forked and statistics are printed in one-shot upon its completion. The second method is to omit the command, and turbostat displays statistics every 5 seconds interval. The 5-second interval can be changed using the --interval option.</p>
<p>Some information is not available on older processors.</p> <h3>Options</h3>
<p>Options can be specified with a single or double '-', and only as much of the option name as necessary to disambiguate it from others is necessary. Note that options are case-sensitive.</p>
<p><b>--add attributes</b> add column with counter having specified 'attributes'. The 'location' attribute is required, all others are optional.</p>
<pre>	location: {<b>msrDDD</b> | <b>msr0xXXX</b> | <b>/sys/path...</b> | <b>perf/&lt;device&gt;/&lt;event&gt;</b>}
		msrDDD is a decimal offset, eg. msr16
		msr0xXXX is a hex offset, eg. msr0x10
		/sys/path... is an absolute path to a sysfs attribute
		&lt;device&gt; is a perf device from /sys/bus/event_source/devices/&lt;device&gt; eg. cstate_core
			On Intel hybrid platforms, instead of one &quot;cpu&quot; perf device there are two, &quot;cpu_core&quot; and &quot;cpu_atom&quot; devices for P and E cores respectively.
			Turbostat, in this case, allow user to use &quot;cpu&quot; device and will automatically detect the type of a CPU and translate it to &quot;cpu_core&quot; and &quot;cpu_atom&quot; accordingly.
			For a complete example see &quot;ADD PERF COUNTER EXAMPLE #2 (using virtual &quot;cpu&quot; device)&quot;.
		&lt;event&gt; is a perf event for given device from /sys/bus/event_source/devices/&lt;device&gt;/events/&lt;event&gt; eg. c1-residency
			perf/cstate_core/c1-residency would then use /sys/bus/event_source/devices/cstate_core/events/c1-residency
	scope: {<b>cpu</b> | <b>core</b> | <b>package</b>}
		sample and print the counter for every cpu, core, or package.
		default: cpu
	size: {<b>u32</b> | <b>u64</b> }
		MSRs are read as 64-bits, u32 truncates the displayed value to 32-bits.
		default: u64
	format: {<b>raw</b> | <b>delta</b> | <b>percent</b> | <b>average</b>}
		'raw' shows the MSR contents in hex.
		'delta' shows the difference in values during the measurement interval.
		'percent' shows the delta as a percentage of the cycles elapsed.
		'average' similar to raw, but also averaged for node/package summaries (or when using -S).
		default: delta
	name: &quot;name_string&quot;
		Any string that does not match a key-word above is used
		as the column header.</pre>
<p><b>--add pmt,[attr_name=attr_value, ...]</b> add column with a PMT (Intel Platform Monitoring Technology) counter in a similar way to --add option above, but require PMT metadata to be supplied to correctly read and display the counter. The metadata can be found in the Intel PMT XML files, hosted at https://github.com/intel/Intel-PMT. For a complete example see &quot;ADD PMT COUNTER EXAMPLE&quot;.</p>
<pre>	name=&quot;name_string&quot;
		For column header.
	type={<b>raw</b>}
		'raw' shows the counter contents in hex.
		default: raw
	format={<b>raw</b> | <b>delta</b>}
		'raw' shows the counter contents in hex.
		'delta' shows the difference in values during the measurement interval.
		default: raw
	domain={<b>cpu%u</b> | <b>core%u</b> | <b>package%u</b>}
		'cpu' per cpu/thread counter.
		'core' per core counter.
		'package' per package counter.
		'%u' denotes id of the domain that the counter is associated with. For example core4 would mean that the counter is associated with core number 4.
	offset=<b>%u</b>
		'%u' offset within the PMT MMIO region.
	lsb=<b>%u</b>
		'%u' least significant bit within the 64 bit value read from 'offset'. Together with 'msb', used to form a read mask.
	msb=<b>%u</b>
		'%u' most significant bit within the 64 bit value read from 'offset'. Together with 'lsb', used to form a read mask.
	guid=<b>%x</b>
		'%x' hex identifier of the PMT MMIO region.</pre>
<p><b>--cpu cpu-set</b> limit output to system summary plus the specified cpu-set. If cpu-set is the string &quot;core&quot;, then the system summary plus the first CPU in each core are printed -- eg. subsequent HT siblings are not printed. Or if cpu-set is the string &quot;package&quot;, then the system summary plus the first CPU in each package is printed. Otherwise, the system summary plus the specified set of CPUs are printed. The cpu-set is ordered from low to high, comma delimited with &quot;..&quot; and &quot;-&quot; permitted to denote a range. eg. 1,2,8,14..17,21-44</p>
<p><b>--hide column</b> do not show the specified built-in columns. May be invoked multiple times, or with a comma-separated list of column names.</p>
<p><b>--enable column</b> show the specified built-in columns, which are otherwise disabled, by default. Currently the only built-in counters disabled by default are &quot;usec&quot;, &quot;Time_Of_Day_Seconds&quot;, &quot;APIC&quot; and &quot;X2APIC&quot;. The column name &quot;all&quot; can be used to enable all disabled-by-default built-in counters.</p>
<p><b>--show column</b> show only the specified built-in columns. May be invoked multiple times, or with a comma-separated list of column names.</p>
<p><b>--show CATEGORY --hide CATEGORY</b> Show and hide also accept a comma-separated-list of CATEGORIES of columns: &quot;all&quot;, &quot;topology&quot;, &quot;idle&quot;, &quot;frequency&quot;, &quot;power&quot;, &quot;cpuidle&quot;, &quot;hwidle&quot;, &quot;swidle&quot;, &quot;cache&quot;, &quot;llc&quot;, &quot;other&quot;. &quot;idle&quot; (enabled by default), includes &quot;hwidle&quot; and &quot;pct_idle&quot;. &quot;cpuidle&quot; (default disabled) includes cpuidle software invocation counters. &quot;swidle&quot; includes &quot;cpuidle&quot; plus &quot;pct_idle&quot;. &quot;hwidle&quot; includes only hardware based idle residency counters. Older versions of turbostat used the term &quot;sysfs&quot; for what is now &quot;swidle&quot;.</p>
<p><b>--Dump</b> displays the raw counter values.</p>
<p><b>--quiet</b> Do not decode and print the system configuration header information.</p>
<p><b>--no-msr</b> Disable all the uses of the MSR driver.</p>
<p><b>--no-perf</b> Disable all the uses of the perf API.</p>
<p><b>--force</b> Force turbostat to run on an unsupported platform (minimal defaults).</p>
<p><b>--interval seconds</b> overrides the default 5.0 second measurement interval.</p>
<p><b>--num_iterations num</b> number of the measurement iterations.</p>
<p><b>--header_iterations num</b> print header every num iterations.</p>
<p><b>--out output_file</b> turbostat output is written to the specified output_file. The file is truncated if it already exists, and it is created if it does not exist.</p>
<p><b>--help</b> displays usage for the most common parameters.</p>
<p><b>--Joules</b> displays energy in Joules, rather than dividing Joules by time to print power in Watts.</p>
<p><b>--list</b> display column header names available for use by --show and --hide, then exit.</p>
<p><b>--Summary</b> limits output to a 1-line System Summary for each interval.</p>
<p><b>--TCC temperature</b> sets the Thermal Control Circuit temperature for systems which do not export that value. This is used for making sense of the Digital Thermal Sensor outputs, as they return degrees Celsius below the TCC activation temperature.</p>
<p><b>--version</b> displays the version.</p>
<p>The <b>command</b> parameter forks <b>command</b>, and upon its exit, displays the statistics gathered since it was forked.</p> <h2>ROW DESCRIPTIONS</h2>
<p>The system configuration dump (if --quiet is not used) is followed by statistics. The first row of the statistics labels the content of each column (below). The second row of statistics is the system summary line. The system summary line has a '-' in the columns for the Package, Core, and CPU. The contents of the system summary line depends on the type of column. Columns that count items (eg. IRQ) show the sum across all CPUs in the system. Columns that show a percentage show the average across all CPUs in the system. Columns that dump raw MSR values simply show 0 in the summary. After the system summary row, each row describes a specific Package/Core/CPU. Note that if the --cpu parameter is used to limit which specific CPUs are displayed, turbostat will still collect statistics for all CPUs in the system and will still show the system summary for all CPUs in the system.</p> <h2>COLUMN DESCRIPTIONS</h2>
<p><b>usec</b> For each CPU, the number of microseconds elapsed during counter collection, including thread migration -- if any. This counter is disabled by default, and is enabled with &quot;--enable usec&quot;, or --debug. On the summary row, usec refers to the total elapsed time to snapshot the procfs/sysfs and collect the counters on all cpus.</p>
<p><b>Time_Of_Day_Seconds</b> For each CPU, the <a href="/docs/linux/man/2-gettimeofday/">gettimeofday</a>(2) value (seconds.subsec since Epoch) when the counters ending the measurement interval were collected. This column is disabled by default, and can be enabled with &quot;--enable Time_Of_Day_Seconds&quot; or &quot;--debug&quot;. On the summary row, Time_Of_Day_Seconds refers to the timestamp following collection of counters on the last CPU.</p>
<p><b>Core</b> processor core number. Note that multiple CPUs per core indicate support for Intel(R) Hyper-Threading Technology (HT).</p>
<p><b>CPU</b> Linux CPU (logical processor) number. Yes, it is okay that on many systems the CPUs are not listed in numerical order -- for efficiency reasons, turbostat runs in topology order, so HT siblings appear together.</p>
<p><b>Package</b> processor package number -- not present on systems with a single processor package.</p>
<p><b>Avg_MHz</b> number of cycles executed divided by time elapsed. Note that this includes idle-time when 0 instructions are executed.</p>
<p><b>Busy%</b> percent of the measurement interval that the CPU executes instructions, aka. % of time in &quot;C0&quot; state.</p>
<p><b>Bzy_MHz</b> average clock rate while the CPU was not idle (ie. in &quot;c0&quot; state).</p>
<p><b>TSC_MHz</b> average MHz that the TSC ran during the entire interval.</p>
<p><b>IRQ</b> The number of interrupts serviced by that CPU during the measurement interval. The system total line is the sum of interrupts serviced across all CPUs. turbostat parses /proc/interrupts to generate this summary.</p>
<p><b>SMI</b> The number of System Management Interrupts serviced CPU during the measurement interval. While this counter is actually per-CPU, SMI are triggered on all processors, so the number should be the same for all CPUs.</p>
<p><b>LLCMRPS</b> Last Level Cache Millions of References Per Second. For CPUs with an L3 LLC, this is the number of references that CPU made to the L3 (and the number of misses that CPU made to it's L2). For CPUs with an L2 LLC, this is the number of references to the L2 (and the number of misses to the CPU's L1). The system summary row shows the sum for all CPUs. In both cases, the value displayed is the actual value divided by 1,000,000. If this value is large, then the LLC%hit column is significant. If this value is small, then the LLC%hit column is not significant.</p>
<p><b>LLC%hit</b> Last Level Cache Hit Rate %. Hit Rate Percent = 100.0 * Hits/References. The system summary row shows the weighted average for all CPUs (100.0 * Sum_Hits/Sum_References).</p>
<p><b>L2MRPS</b> Level-2 Cache Millions of References Per Second. For CPUs with an L2 LLC, this is the same as LLC references. The system summary row shows the sum for all CPUs. In both cases, the value displayed is the actual value divided by 1,000,000. If this value is large, then the L2%hit column is significant. If this value is small, then the L2%hit column is not significant.</p>
<p><b>L2%hit</b> Level-2 Cache Hit Rate %. Hit Rate Percent = 100.0 * Hits/References. The system summary row shows the weighted average for all CPUs (100.0 * (Sum_Hits)/Sum_References).</p>
<p><b>C1, C2, C3...</b> The number times Linux requested the C1, C2, C3 idle state during the measurement interval. The system summary line shows the sum for all CPUs. These are C-state names as exported in /sys/devices/system/cpu/cpu*/cpuidle/state*/name. While their names are generic, their attributes are processor specific. They the system description section of output shows what MWAIT sub-states they are mapped to on each system. These counters are in the &quot;cpuidle&quot; group, which is disabled, by default.</p>
<p><b>C1+, C2+, C3+...</b> The idle governor idle state misprediction statistics. Indicates the number times Linux requested the C1, C2, C3 idle state during the measurement interval, but should have requested a deeper idle state (if it exists and enabled). These statistics come from the /sys/devices/system/cpu/cpu*/cpuidle/state*/below file. These counters are in the &quot;cpuidle&quot; group, which is disabled, by default.</p>
<p><b>C1-, C2-, C3-...</b> The idle governor idle state misprediction statistics. Indicates the number times Linux requested the C1, C2, C3 idle state during the measurement interval, but should have requested a shallower idle state (if it exists and enabled). These statistics come from the /sys/devices/system/cpu/cpu*/cpuidle/state*/above file. These counters are in the &quot;cpuidle&quot; group, which is disabled, by default.</p>
<p><b>C1%, C2%, C3%</b> The residency percentage that Linux requested C1, C2, C3.... The system summary is the average of all CPUs in the system. Note that these are software, reflecting what was requested. The hardware counters reflect what was actually achieved. These counters are in the &quot;pct_idle&quot; group, which is enabled by default.</p>
<p><b>CPU%c1, CPU%c3, CPU%c6, CPU%c7</b> show the percentage residency in hardware core idle states. These numbers are from hardware residency counters and are in the &quot;hwidle&quot; group, which is enabled, by default.</p>
<p><b>CoreTmp</b> Degrees Celsius reported by the per-core Digital Thermal Sensor.</p>
<p><b>PkgTmp</b> Degrees Celsius reported by the per-package Package Thermal Monitor.</p>
<p><b>CoreThr</b> Core Thermal Throttling events during the measurement interval. Note that events since boot can be find in /sys/devices/system/cpu/cpu*/thermal_throttle/*</p>
<p><b>GFX%rc6</b> The percentage of time the GPU is in the &quot;render C6&quot; state, rc6, during the measurement interval. From /sys/class/drm/card0/power/rc6_residency_ms or /sys/class/drm/card0/gt/gt0/rc6_residency_ms or /sys/class/drm/card0/device/tile0/gtN/gtidle/idle_residency_ms depending on the graphics driver being used.</p>
<p><b>GFXMHz</b> Instantaneous snapshot of what sysfs presents at the end of the measurement interval. From /sys/class/graphics/fb0/device/drm/card0/gt_cur_freq_mhz or /sys/class/drm/card0/gt_cur_freq_mhz or /sys/class/drm/card0/gt/gt0/rps_cur_freq_mhz or /sys/class/drm/card0/device/tile0/gtN/freq0/cur_freq depending on the graphics driver being used.</p>
<p><b>GFXAMHz</b> Instantaneous snapshot of what sysfs presents at the end of the measurement interval. From /sys/class/graphics/fb0/device/drm/card0/gt_act_freq_mhz or /sys/class/drm/card0/gt_act_freq_mhz or /sys/class/drm/card0/gt/gt0/rps_act_freq_mhz or /sys/class/drm/card0/device/tile0/gtN/freq0/act_freq depending on the graphics driver being used.</p>
<p><b>SAM%mc6</b> The percentage of time the SA Media is in the &quot;module C6&quot; state, mc6, during the measurement interval. From /sys/class/drm/card0/gt/gt1/rc6_residency_ms or /sys/class/drm/card0/device/tile0/gtN/gtidle/idle_residency_ms depending on the graphics driver being used.</p>
<p><b>SAMMHz</b> Instantaneous snapshot of what sysfs presents at the end of the measurement interval. From /sys/class/drm/card0/gt/gt1/rps_cur_freq_mhz or /sys/class/drm/card0/device/tile0/gtN/freq0/cur_freq depending on the graphics driver being used.</p>
<p><b>SAMAMHz</b> Instantaneous snapshot of what sysfs presents at the end of the measurement interval. From /sys/class/drm/card0/gt/gt1/rps_act_freq_mhz or /sys/class/drm/card0/device/tile0/gtN/freq0/act_freq depending on the graphics driver being used.</p>
<p><b>Totl%C0</b> Weighted percentage of time that CPUs are busy. If N CPUs are busy during an interval, the percentage is N * 100%.</p>
<p><b>Any%C0</b> Percentage of time that at least one CPU is busy.</p>
<p><b>GFX%C0</b> Percentage of time that at least one GFX compute engine is busy.</p>
<p><b>CPUGFX%</b> Percentage of time that at least one CPU is busy at the same time as at least one Graphics compute engine is busy.</p>
<p><b>Pkg%pc2, Pkg%pc3, Pkg%pc6, Pkg%pc7</b> percentage residency in hardware package idle states. These numbers are from hardware residency counters.</p>
<p><b>PkgWatt</b> Watts consumed by the whole package.</p>
<p><b>CorWatt</b> Watts consumed by the core part of the package.</p>
<p><b>GFXWatt</b> Watts consumed by the Graphics part of the package -- available only on client processors.</p>
<p><b>RAMWatt</b> Watts consumed by the DRAM DIMMS -- available only on server processors.</p>
<p><b>SysWatt</b> Watts consumed by the whole platform (RAPL PSYS).</p>
<p><b>PKG_%</b> percent of the interval that RAPL throttling was active on the Package. Note that the system summary is the sum of the package throttling time, and thus may be higher than 100% on a multi-package system. Note that the meaning of this field is model specific. For example, some hardware increments this counter when RAPL responds to thermal limits, but does not increment this counter when RAPL responds to power limits. Comparing PkgWatt and PkgTmp to system limits is necessary.</p>
<p><b>RAM_%</b> percent of the interval that RAPL throttling was active on DRAM.</p>
<p><b>UncMHz</b> per-package uncore MHz, instantaneous sample.</p>
<p><b>UMHz1.0</b> per-package uncore MHz for pm_domain=1 and fabric_cluster=0, instantaneous sample. System summary is the average of all packages. Intel Granite Rapids systems use pm_domains 0-2 for CPUs, and 3-4 for IO, with cluster always 0. For the &quot;--show&quot; and &quot;--hide&quot; options, use &quot;UncMHz&quot; to operate on all UMHz*.* as a group.</p> <h2>TOO MUCH INFORMATION EXAMPLE</h2>
<p>By default, turbostat dumps all possible information -- a system configuration header, followed by columns for all counters. This is ideal for remote debugging, use the &quot;--out&quot; option to save everything to a text file, and get that file to the expert helping you debug.</p>
<p>When you are not interested in all that information, and there are several ways to see only what you want. First the &quot;--quiet&quot; option will skip the configuration information, and turbostat will show only the counter columns. Second, you can reduce the columns with the &quot;--hide&quot; and &quot;--show&quot; options. If you use the &quot;--show&quot; option, then turbostat will show only the columns you list. If you use the &quot;--hide&quot; option, turbostat will show all columns, except the ones you list.</p>
<p>To find out what columns are available for --show and --hide, the &quot;--list&quot; option is available. Usually, the CATEGORY names above are used to refer to groups of counters. Also, for convenience, the special string &quot;sysfs&quot; can be used to refer to all of the sysfs C-state counters at once:</p>

<pre>sudo ./turbostat --show sysfs --quiet sleep 10
10.003837 sec
	C1	C1E	C3	C6	C7s	C1%	C1E%	C3%	C6%	C7s%
	4	21	2	2	459	0.14	0.82	0.00	0.00	98.93
	1	17	2	2	130	0.00	0.02	0.00	0.00	99.80
	0	0	0	0	31	0.00	0.00	0.00	0.00	99.95
	2	1	0	0	52	1.14	6.49	0.00	0.00	92.21
	1	2	0	0	52	0.00	0.08	0.00	0.00	99.86
	0	0	0	0	71	0.00	0.00	0.00	0.00	99.89
	0	0	0	0	25	0.00	0.00	0.00	0.00	99.96
	0	0	0	0	74	0.00	0.00	0.00	0.00	99.94
	0	1	0	0	24	0.00	0.00	0.00	0.00	99.84</pre> <h2>ONE SHOT COMMAND EXAMPLE</h2>
<p>If turbostat is invoked with a command, it will fork that command and output the statistics gathered after the command exits. In this case, turbostat output goes to stderr, by default. Output can instead be saved to a file using the --out option. In this example, the &quot;sleep 10&quot; command is forked, and turbostat waits for it to complete before saving all statistics into &quot;ts.out&quot;. Note that &quot;sleep 10&quot; is not part of turbostat, but is simply an example of a command that turbostat can fork. The &quot;ts.out&quot; file is what you want to edit in a very wide window, paste into a spreadsheet, or attach to a bugzilla entry.</p>

<pre>[root@hsw]# ./turbostat -o ts.out sleep 10
[root@hsw]#</pre>
 <h2>PERIODIC INTERVAL EXAMPLE</h2>
<p>Without a command to fork, turbostat displays statistics ever 5 seconds. Periodic output goes to stdout, by default, unless --out is used to specify an output file. The 5-second interval can be changed with the &quot;-i sec&quot; option.</p>
<pre>sudo turbostat --quiet --show CPU,frequency
	Core	CPU	Avg_MHz	Busy%	Bzy_MHz	TSC_MHz	CPU%c7	UncMhz
	-	-	524	12.48	4198	3096	74.53	3800
	0	0	4	0.09	4081	3096	98.88	3800
	0	4	1	0.02	4063	3096
	1	1	2	0.06	4063	3096	99.60
	1	5	2	0.05	4070	3096
	2	2	4178	99.52	4199	3096	0.00
	2	6	3	0.08	4159	3096
	3	3	1	0.04	4046	3096	99.66
	3	7	0	0.01	3989	3096
	Core	CPU	Avg_MHz	Busy%	Bzy_MHz	TSC_MHz	CPU%c7	UncMhz
	-	-	525	12.52	4198	3096	74.54	3800
	0	0	4	0.10	4051	3096	99.49	3800
	0	4	2	0.04	3993	3096
	1	1	3	0.07	4054	3096	99.56
	1	5	4	0.10	4018	3096
	2	2	4178	99.51	4199	3096	0.00
	2	6	4	0.09	4143	3096
	3	3	2	0.06	4026	3096	99.10
	3	7	7	0.17	4074	3096</pre>
<p>This example also shows the use of the --show option to show only the desired columns.</p>
 <h2>SYSTEM CONFIGURATION INFORMATION EXAMPLE</h2>
<p>By default, turbostat always dumps system configuration information before taking measurements. In the example above, &quot;--quiet&quot; is used to suppress that output. Here is an example of the configuration information:</p>
<pre>turbostat version 2022.04.16 - Len Brown &lt;lenb@kernel.org&gt;
Kernel command line: BOOT_IMAGE=/boot/vmlinuz-5.18.0-rc6-00001-ge6891250e3b5 ...
CPUID(0): GenuineIntel 0x16 CPUID levels
CPUID(1): family:model:stepping 0x6:9e:9 (6:158:9) microcode 0xea
CPUID(0x80000000): max_extended_levels: 0x80000008
CPUID(1): SSE3 MONITOR - EIST TM2 TSC MSR ACPI-TM HT TM
CPUID(6): APERF, TURBO, DTS, PTM, HWP, HWPnotify, HWPwindow, HWPepp, No-HWPpkg, EPB
cpu7: MSR_IA32_MISC_ENABLE: 0x00850089 (TCC EIST MWAIT PREFETCH TURBO)
CPUID(7): SGX
cpu7: MSR_IA32_FEATURE_CONTROL: 0x00000005 (Locked )
CPUID(0x15): eax_crystal: 2 ebx_tsc: 258 ecx_crystal_hz: 0
TSC: 3096 MHz (24000000 Hz * 258 / 2 / 1000000)
CPUID(0x16): base_mhz: 3100 max_mhz: 4200 bus_mhz: 100
cpu7: MSR_MISC_PWR_MGMT: 0x00401cc0 (ENable-EIST_Coordination DISable-EPB DISable-OOB)
RAPL: 5825 sec. Joule Counter Range, at 45 Watts
cpu7: MSR_PLATFORM_INFO: 0x80839f1011f00
8 * 100.0 = 800.0 MHz max efficiency frequency
31 * 100.0 = 3100.0 MHz base frequency
cpu7: MSR_IA32_POWER_CTL: 0x002c005d (C1E auto-promotion: DISabled)
cpu7: MSR_TURBO_RATIO_LIMIT: 0x2728292a
39 * 100.0 = 3900.0 MHz max turbo 4 active cores
40 * 100.0 = 4000.0 MHz max turbo 3 active cores
41 * 100.0 = 4100.0 MHz max turbo 2 active cores
42 * 100.0 = 4200.0 MHz max turbo 1 active cores
cpu7: MSR_CONFIG_TDP_NOMINAL: 0x0000001f (base_ratio=31)
cpu7: MSR_CONFIG_TDP_LEVEL_1: 0x00000000 ()
cpu7: MSR_CONFIG_TDP_LEVEL_2: 0x00000000 ()
cpu7: MSR_CONFIG_TDP_CONTROL: 0x80000000 ( lock=1)
cpu7: MSR_TURBO_ACTIVATION_RATIO: 0x00000000 (MAX_NON_TURBO_RATIO=0 lock=0)
cpu7: MSR_PKG_CST_CONFIG_CONTROL: 0x1e008008 (UNdemote-C3, UNdemote-C1, demote-C3, demote-C1, locked, pkg-cstate-limit=8 (unlimited))
Uncore Frequency pkg0 die0: 800 - 3900 MHz (800 - 3900 MHz)
/dev/cpu_dma_latency: 2000000000 usec (default)
current_driver: intel_idle
current_governor: menu
current_governor_ro: menu
cpu7: POLL: CPUIDLE CORE POLL IDLE
cpu7: C1: MWAIT 0x00
cpu7: C1E: MWAIT 0x01
cpu7: C3: MWAIT 0x10
cpu7: C6: MWAIT 0x20
cpu7: C7s: MWAIT 0x33
cpu7: C8: MWAIT 0x40
cpu7: C9: MWAIT 0x50
cpu7: C10: MWAIT 0x60
cpu7: cpufreq driver: intel_pstate
cpu7: cpufreq governor: performance
cpufreq intel_pstate no_turbo: 0
cpu7: MSR_MISC_FEATURE_CONTROL: 0x00000000 (L2-Prefetch L2-Prefetch-pair L1-Prefetch L1-IP-Prefetch)
cpu0: MSR_PM_ENABLE: 0x00000001 (HWP)
cpu0: MSR_HWP_CAPABILITIES: 0x01101f53 (high 83 guar 31 eff 16 low 1)
cpu0: MSR_HWP_REQUEST: 0x00005353 (min 83 max 83 des 0 epp 0x0 window 0x0 pkg 0x0)
cpu0: MSR_HWP_INTERRUPT: 0x00000001 (EN_Guaranteed_Perf_Change, Dis_Excursion_Min)
cpu0: MSR_HWP_STATUS: 0x00000004 (No-Guaranteed_Perf_Change, No-Excursion_Min)
cpu0: EPB: 6 (balanced)
cpu0: MSR_RAPL_POWER_UNIT: 0x000a0e03 (0.125000 Watts, 0.000061 Joules, 0.000977 sec.)
cpu0: MSR_PKG_POWER_INFO: 0x00000168 (45 W TDP, RAPL 0 - 0 W, 0.000000 sec.)
cpu0: MSR_PKG_POWER_LIMIT: 0x42820800218208 (UNlocked)
cpu0: PKG Limit #1: ENabled (65.000 Watts, 64.000000 sec, clamp ENabled)
cpu0: PKG Limit #2: ENabled (65.000 Watts, 0.002441* sec, clamp DISabled)
cpu0: MSR_VR_CURRENT_CONFIG: 0x00000000
cpu0: PKG Limit #4: 0.000000 Watts (UNlocked)
cpu0: MSR_DRAM_POWER_LIMIT: 0x5400de00000000 (UNlocked)
cpu0: DRAM Limit: DISabled (0.000 Watts, 0.000977 sec, clamp DISabled)
cpu0: MSR_PP0_POLICY: 0
cpu0: MSR_PP0_POWER_LIMIT: 0x00000000 (UNlocked)
cpu0: Cores Limit: DISabled (0.000 Watts, 0.000977 sec, clamp DISabled)
cpu0: MSR_PP1_POLICY: 0
cpu0: MSR_PP1_POWER_LIMIT: 0x00000000 (UNlocked)
cpu0: GFX Limit: DISabled (0.000 Watts, 0.000977 sec, clamp DISabled)
cpu0: MSR_IA32_TEMPERATURE_TARGET: 0x00640000 (100 C) (100 default - 0 offset)
cpu0: MSR_IA32_PACKAGE_THERM_STATUS: 0x88200800 (68 C)
cpu0: MSR_IA32_PACKAGE_THERM_INTERRUPT: 0x00000003 (100 C, 100 C)
cpu7: MSR_PKGC3_IRTL: 0x0000884e (valid, 79872 ns)
cpu7: MSR_PKGC6_IRTL: 0x00008876 (valid, 120832 ns)
cpu7: MSR_PKGC7_IRTL: 0x00008894 (valid, 151552 ns)
cpu7: MSR_PKGC8_IRTL: 0x000088fa (valid, 256000 ns)
cpu7: MSR_PKGC9_IRTL: 0x0000894c (valid, 339968 ns)
cpu7: MSR_PKGC10_IRTL: 0x00008bf2 (valid, 1034240 ns)</pre>
<p>The <b>max efficiency</b> frequency, a.k.a. Low Frequency Mode, is the frequency available at the minimum package voltage. The <b>TSC frequency</b> is the base frequency of the processor -- this should match the brand string in /proc/cpuinfo. This base frequency should be sustainable on all CPUs indefinitely, given nominal power and cooling. The remaining rows show what maximum turbo frequency is possible depending on the number of idle cores. Note that not all information is available on all processors.</p> <h2>ADD COUNTER EXAMPLE</h2>
<p>Here we limit turbostat to showing just the CPU number for cpu0 - cpu3. We add a counter showing the 32-bit raw value of MSR 0x199 (MSR_IA32_PERF_CTL), labeling it with the column header, &quot;PRF_CTRL&quot;, and display it only once, after the conclusion of a 0.1 second sleep.</p>
<pre>sudo ./turbostat --quiet --cpu 0-3 --show CPU --add msr0x199,u32,raw,PRF_CTRL sleep .1
0.101604 sec
CPU	  PRF_CTRL
-	0x00000000
0	0x00000c00
1	0x00000800
2	0x00000a00
3	0x00000800
</pre>
 <h2>ADD PERF COUNTER EXAMPLE</h2>
<p>Here we limit turbostat to showing just the CPU number for cpu0 - cpu3. We add a counter showing time spent in C1 core cstate, labeling it with the column header, &quot;pCPU%c1&quot;, and display it only once, after the conclusion of 0.1 second sleep. We also show CPU%c1 built-in counter that should show similar values.</p>
<pre>sudo ./turbostat --quiet --cpu 0-3 --show CPU,CPU%c1 --add perf/cstate_core/c1-residency,cpu,delta,percent,pCPU%c1 sleep .1
0.102448 sec
CPU     pCPU%c1 CPU%c1
-       34.89   34.89
0       45.99   45.99
1       45.94   45.94
2       23.83   23.83
3       23.84   23.84
</pre>
 <h2>ADD PERF COUNTER EXAMPLE #2 (using virtual cpu device)</h2>
<p>Here we run on hybrid, Meteor Lake platform. We limit turbostat to show output for just cpu0 (pcore) and cpu4 (ecore). We add a counter showing number of L3 cache misses, using virtual &quot;cpu&quot; device, labeling it with the column header, &quot;VCMISS&quot;. We add a counter showing number of L3 cache misses, using virtual &quot;cpu_core&quot; device, labeling it with the column header, &quot;PCMISS&quot;. This will fail on ecore cpu4. We add a counter showing number of L3 cache misses, using virtual &quot;cpu_atom&quot; device, labeling it with the column header, &quot;ECMISS&quot;. This will fail on pcore cpu0. We display it only once, after the conclusion of 0.1 second sleep.</p>
<pre>sudo ./turbostat --quiet --cpu 0,4 --show CPU --add perf/cpu/cache-misses,cpu,delta,VCMISS --add perf/cpu_core/cache-misses,cpu,delta,PCMISS --add perf/cpu_atom/cache-misses,cpu,delta,ECMISS sleep 5
turbostat: added_perf_counters_init_: perf/cpu_atom/cache-misses: failed to open counter on cpu0
turbostat: added_perf_counters_init_: perf/cpu_core/cache-misses: failed to open counter on cpu4
5.001207 sec
CPU	ECMISS		PCMISS		VCMISS
-	41586506	46291219	87877749
4	83173012	0		83173040
0	0		92582439	92582458</pre>
 <h2>ADD PMT COUNTER EXAMPLE</h2>
<p>Here we limit turbostat to showing just the CPU number 0. We add two counters, showing crystal clock count and the DC6 residency. All the parameters passed are based on the metadata found in the PMT XML files.</p>
<p>For the crystal clock count, we label it with the column header, &quot;XTAL&quot;, we set the type to 'raw', to read the number of clock ticks in hex, we set the format to 'delta', to display the difference in ticks during the measurement interval, we set the domain to 'package0', to collect it and associate it with the whole package number 0, we set the offset to '0', which is a offset of the counter within the PMT MMIO region, we set the lsb and msb to cover all 64 bits of the read 64 bit value, and finally we set the guid to '0x1a067102', that identifies the PMT MMIO region to which the 'offset' is applied to read the counter value.</p>
<p>For the DC6 residency counter, we label it with the column header, &quot;Die%c6&quot;, we set the type to 'txtal_time', to obtain the percent residency value we set the format to 'delta', to display the difference in ticks during the measurement interval, we set the domain to 'package0', to collect it and associate it with the whole package number 0, we set the offset to '0', which is a offset of the counter within the PMT MMIO region, we set the lsb and msb to cover all 64 bits of the read 64 bit value, and finally we set the guid to '0x1a067102', that identifies the PMT MMIO region to which the 'offset' is applied to read the counter value.</p>

<pre>sudo ./turbostat --quiet --cpu 0 --show CPU --add pmt,name=XTAL,type=raw,format=delta,domain=package0,offset=0,lsb=0,msb=63,guid=0x1a067102 --add pmt,name=Die%c6,type=txtal_time,format=delta,domain=package0,offset=120,lsb=0,msb=63,guid=0x1a067102
0.104352 sec
CPU                   XTAL      Die%c6
-       0x0000006d4d957ca7      0.00
0       0x0000006d4d957ca7      0.00
0.102448 sec</pre>
 <h2>INPUT</h2>
<p>For interval-mode, turbostat will immediately end the current interval when it sees a newline on standard input. turbostat will then start the next interval. Control-C will be send a SIGINT to turbostat, which will immediately abort the program with no further processing.</p> <h2>SIGNALS</h2>
<p>SIGINT will interrupt interval-mode. The end-of-interval data will be collected and displayed before turbostat exits.</p>
<p>SIGUSR1 will end current interval, end-of-interval data will be collected and displayed before turbostat starts a new interval.</p> <h2>NOTES</h2>
<p><b>turbostat </b> must be run as root. Alternatively, non-root users can be enabled to run turbostat this way:</p>
<p># setcap cap_sys_admin,cap_sys_rawio,cap_sys_nice=+ep path/to/turbostat</p>
<p># chmod +r /dev/cpu/*/msr</p>
<p># chmod +r /dev/cpu_dma_latency</p>
<p><b>turbostat </b> reads hardware counters, but doesn't write them. So it will not interfere with the OS or other programs, including multiple invocations of itself.</p>
<p><b>turbostat </b> may work poorly on Linux-2.6.20 through 2.6.29, as <b>acpi-cpufreq </b>periodically cleared the APERF and MPERF MSRs in those kernels.</p>
<p>AVG_MHz = APERF_delta/measurement_interval. This is the actual number of elapsed cycles divided by the entire sample interval -- including idle time. Note that this calculation is resilient to systems lacking a non-stop TSC.</p>
<p>TSC_MHz = TSC_delta/measurement_interval. On a system with an invariant TSC, this value will be constant and will closely match the base frequency value shown in the brand string in /proc/cpuinfo. On a system where the TSC stops in idle, TSC_MHz will drop below the processor's base frequency.</p>
<p>Busy% = MPERF_delta/TSC_delta</p>
<p>Bzy_MHz = TSC_delta*APERF_delta/MPERF_delta/measurement_interval</p>
<p>Note that these calculations depend on TSC_delta, so they are not reliable during intervals when TSC_MHz is not running at the base frequency.</p>
<p>Turbostat data collection is not atomic. Extremely short measurement intervals (much less than 1 second), or system activity that prevents turbostat from being able to run on all CPUS to quickly collect data, will result in inconsistent results.</p>
<p>The APERF, MPERF MSRs are defined to count non-halted cycles. Although it is not guaranteed by the architecture, turbostat assumes that they count at TSC rate, which is true on all processors tested to date.</p>
 <h2>REFERENCES</h2>
<p>Volume 3B: System Programming Guide&quot; https://www.intel.com/products/processor/manuals/</p>
 <h2>RUN THE LATEST VERSION</h2>
<p>If turbostat complains that it doesn't recognize your processor, please try the latest version.</p>
<p>The latest version of turbostat does not require the latest version of the Linux kernel. However, some features, such as <a href="/docs/linux/man/1-perf/">perf</a>(1) counters, do require kernel support.</p>
<p>The latest turbostat release is available in the upstream Linux Kernel source tree. eg. &quot;git pull https://git.kernel.org/pub/scm/linux/kernel/git/torvalds/linux.git&quot; and run make in tools/power/x86/turbostat/.</p>
<p>n.b. &quot;make install&quot; will update your system manually, but a distro update may subsequently downgrade your turbostat to an older version. For this reason, manually installing to /usr/local/bin may be what you want.</p>
<p>Note that turbostat/Makefile has a &quot;make snapshot&quot; target, which will create a tar file that can build without a local kernel source tree.</p>
<p>If the upstream version isn't new enough, the development tree can be found here: &quot;git pull https://git.kernel.org/pub/scm/linux/kernel/git/lenb/linux.git turbostat&quot;</p>
<p>If the development tree doesn't work, please contact the author via chat, or via email with the word &quot;turbostat&quot; on the Subject line.</p>
<p>An old turbostat binary may run on unknown hardware by using &quot;--force&quot;, but results are unsupported.</p> <h2>FILES</h2>
<pre>/sys/bus/event_source/devices/
/dev/cpu/*/msr
/sys/class/intel_pmt/
/sys/devices/system/cpu/</pre>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-perf/">perf</a>(1), <a href="/docs/linux/man/4-msr/">msr</a>(4), <a href="/docs/linux/man/8-vmstat/">vmstat</a>(8)</p> <h2>AUTHOR</h2>
<pre>Written by Len Brown &lt;len.brown@intel.com&gt;</pre>
