---
title: "cpufreq(4)"
name: "cpufreq"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cpufreq/"
description: "cpufreq – CPU frequency control framework"
---

<p><code>cpufreq</code> – CPU frequency control framework</p> <h2>SYNOPSIS</h2>
<p>device cpufreq</p><pre><code>#include &lt;sys/cpu.h&gt;
int
cpufreq_levels(device_t dev, struct cf_level *levels, int *count);
int
cpufreq_set(device_t dev, const struct cf_level *level, int priority);
int
cpufreq_get(device_t dev, struct cf_level *level);
int
cpufreq_drv_settings(device_t dev, struct cf_setting *sets, int *count);
int
cpufreq_drv_type(device_t dev, int *type);
int
cpufreq_drv_set(device_t dev, const struct cf_setting *set);
int
cpufreq_drv_get(device_t dev, struct cf_setting *set);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cpufreq</code> driver provides a unified kernel and user interface to CPU frequency control drivers. It combines multiple drivers offering different settings into a single interface of all possible levels. Users can access this interface directly via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) or by indicating to /etc/rc.d/power_profile that it should switch settings when the AC line state changes via rc.conf(5).</p> <h2>SYSCTL VARIABLES</h2>
<p>These settings may be overridden by kernel drivers requesting alternate settings. If this occurs, the original values will be restored once the condition has passed (e.g., the system has cooled sufficiently). If a sysctl cannot be set due to an override condition, it will return <code>EPERM</code>.</p>
<p>The frequency cannot be changed if TSC is in use as the timecounter. This is because the timecounter system needs to use a source that has a constant rate. The timecounter source can be changed with the kern.timecounter.hardware sysctl. Available modes are in kern.timecounter.choice sysctl entry.</p>
<dl> 
<dt><var>dev.cpu.%d.freq</var></dt> 
<dd>Current active CPU frequency in MHz.</dd> 
<dt><var>dev.cpu.%d.freq_levels</var></dt> 
<dd>Currently available levels for the CPU (frequency/power usage). Values are in units of MHz and milliwatts.</dd> 
<dt><var>dev.DEVICE.%d.freq_settings</var></dt> 
<dd>Currently available settings for the driver (frequency/power usage). Values are in units of MHz and milliwatts. This is helpful for understanding which settings are offered by which driver for debugging purposes.</dd> 
<dt><var>debug.cpufreq.lowest</var></dt> 
<dd>Lowest CPU frequency in MHz to offer to users. This setting is also accessible via a tunable with the same name. This can be used to disable very low levels that may be unusable on some systems.</dd> 
<dt><var>debug.cpufreq.verbose</var></dt> 
<dd>Print verbose messages. This setting is also accessible via a tunable with the same name.</dd>
</dl> <h2>SUPPORTED DRIVERS</h2>
<p>The following device drivers offer absolute frequency control via the <code>cpufreq</code> interface. Usually, only one of these can be active at a time.</p>

<dl> 
<dt>acpi_perf</dt> 
<dd>ACPI CPU performance states</dd> 
<dt>est</dt> 
<dd>Intel Enhanced SpeedStep</dd> 
<dt>ichss</dt> 
<dd>Intel SpeedStep for ICH</dd> 
<dt>powernow</dt> 
<dd>AMD PowerNow! and Cool'n'Quiet for K7 and K8</dd> 
<dt>smist</dt> 
<dd>Intel SMI-based SpeedStep for PIIX4</dd>
</dl>
<p>The following device drivers offer relative frequency control and have an additive effect:</p>

<dl> 
<dt>acpi_throttle</dt> 
<dd>ACPI CPU throttling</dd> 
<dt>p4tcc</dt> 
<dd>Pentium 4 Thermal Control Circuitry</dd>
</dl> <h2>KERNEL INTERFACE</h2>
<p>Kernel components can query and set CPU frequencies through the <code>cpufreq</code> kernel interface. This involves obtaining a <code>cpufreq</code> device, calling <code>cpufreq_levels</code>() to get the currently available frequency levels, checking the current level with <code>cpufreq_get</code>(), and setting a new one from the list with <code>cpufreq_set</code>(). Each level may actually reference more than one <code>cpufreq</code> driver but kernel components do not need to be aware of this. The <var>total_set</var> element of <var>struct cf_level</var> provides a summary of the frequency and power for this level. Unknown or irrelevant values are set to <code>CPUFREQ_VAL_UNKNOWN</code>.</p>
<p>The <code>cpufreq_levels</code>() method takes a <code>cpufreq</code> device and an empty array of <var>levels</var>. The <var>count</var> value should be set to the number of levels available and after the function completes, will be set to the actual number of levels returned. If there are more levels than <var>count</var> will allow, it should return <code>E2BIG</code>.</p>
<p>The <code>cpufreq_get</code>() method takes a pointer to space to store a <var>level</var>. After successful completion, the output will be the current active level and is equal to one of the levels returned by <code>cpufreq_levels</code>().</p>
<p>The <code>cpufreq_set</code>() method takes a pointer a <var>level</var> and attempts to activate it. The <var>priority</var> (i.e., <code>CPUFREQ_PRIO_KERN</code>) tells <code>cpufreq</code> whether to override previous settings while activating this level. If <var>priority</var> is higher than the current active level, that level will be saved and overridden with the new level. If a level is already saved, the new level is set without overwriting the older saved level. If <code>cpufreq_set</code>() is called with a <code>NULL</code> <var>level</var>, the saved level will be restored. If there is no saved level, <code>cpufreq_set</code>() will return <code>ENXIO</code>. If <var>priority</var> is lower than the current active level's priority, this method returns <code>EPERM</code>.</p> <h2>DRIVER INTERFACE</h2>
<p>Kernel drivers offering hardware-specific CPU frequency control export their individual settings through the <code>cpufreq</code> driver interface. This involves implementing these methods: <code>cpufreq_drv_settings</code>(), <code>cpufreq_drv_type</code>(), <code>cpufreq_drv_set</code>(), and <code>cpufreq_drv_get</code>(). Additionally, the driver must attach a device as a child of a CPU device so that these methods can be called by the <code>cpufreq</code> framework.</p>
<p>The <code>cpufreq_drv_settings</code>() method returns an array of currently available settings, each of type <var>struct cf_setting</var>. The driver should set unknown or irrelevant values to <code>CPUFREQ_VAL_UNKNOWN</code>. All the following elements for each setting should be returned:</p> <pre>struct cf_setting {
	int	freq;	/* CPU clock in MHz or 100ths of a percent. */
	int	volts;	/* Voltage in mV. */
	int	power;	/* Power consumed in mW. */
	int	lat;	/* Transition latency in us. */
	device_t dev;	/* Driver providing this setting. */
};</pre> <p>On entry to this method, <var>count</var> contains the number of settings that can be returned. On successful completion, the driver sets it to the actual number of settings returned. If the driver offers more settings than <var>count</var> will allow, it should return <code>E2BIG</code>.</p>
<p>The <code>cpufreq_drv_type</code>() method indicates the type of settings it offers, either <code>CPUFREQ_TYPE_ABSOLUTE</code> or <code>CPUFREQ_TYPE_RELATIVE</code>. Additionally, the driver may set the <code>CPUFREQ_FLAG_INFO_ONLY</code> flag if the settings it provides are information for other drivers only and cannot be passed to <code>cpufreq_drv_set</code>() to activate them.</p>
<p>The <code>cpufreq_drv_set</code>() method takes a driver setting and makes it active. If the setting is invalid or not currently available, it should return <code>EINVAL</code>.</p>
<p>The <code>cpufreq_drv_get</code>() method returns the currently-active driver setting. The <var>struct cf_setting</var> returned must be valid for passing to <code>cpufreq_drv_set</code>(), including all elements being filled out correctly. If the driver cannot infer the current setting (even by estimating it with <code>cpu_est_clockrate</code>()) then it should set all elements to <code>CPUFREQ_VAL_UNKNOWN</code>.</p> <h2>SEE ALSO</h2>
<p>acpi(4), est(4), timecounters(4), powerd(8), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>AUTHORS</h2>
<p>Nate Lawson <br/> Bruno Ducrot contributed the powernow driver.</p> <h2>BUGS</h2>
<p>The following drivers have not yet been converted to the <code>cpufreq</code> interface: longrun(4).</p>
<p>Notification of CPU and bus frequency changes is not implemented yet.</p>
<p>When multiple CPUs offer frequency control, they cannot be set to different levels and must all offer the same frequency settings.</p>
