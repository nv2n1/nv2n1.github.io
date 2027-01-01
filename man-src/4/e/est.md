---
title: "est(4)"
name: "est"
section: "4"
letter: "e"
url: "/docs/linux/man/4-est/"
description: "est – Enhanced Speedstep Technology"
---

<p><code>est</code> – Enhanced Speedstep Technology</p> <h2>SYNOPSIS</h2>
<p>To compile this capability into your kernel place the following line in your kernel configuration file:</p><p>device cpufreq</p><h2>DESCRIPTION</h2>
<p>The <code>est</code> interface provides support for the Intel Enhanced Speedstep Technology.</p>
<p>Note that <code>est</code> capabilities are automatically loaded by the cpufreq(4) driver.</p> <h2>LOADER TUNABLES</h2>
<p>The <code>est</code> interface is intended to allow cpufreq(4) to access and implement Intel Enhanced SpeedStep Technology via acpi(4) and the acpi_perf interface accessors. If the default settings are not optimal, the following sysctls can be used to modify or monitor <code>est</code> behavior.</p>
<dl> 
<dt>hw.est.msr_info</dt> 
<dd>Attempt to infer information from direct probing of the msr. Should only be used in diagnostic cases. (default 0)</dd> 
<dt>hw.est.strict</dt> 
<dd>Validate frequency requested is accepted by the CPU when set. It appears that this will only work on single core cpus. (default 0)</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) values are available</p>
<dl> 
<dt><var>dev.est.%d.%desc</var></dt> 
<dd>Description of support, almost always Enhanced SpeedStep Frequency Control.</dd> 
<dt>dev.est.0.%desc: Enhanced SpeedStep Frequency Control</dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.est.%d.%driver</var></dt> 
<dd>Driver in use, always est.</dd> 
<dt>dev.est.0.%driver: est</dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.est.%d.%parent</var></dt> 
<dd>The CPU that is exposing these frequencies. For example <var>cpu0</var>.</dd> 
<dt>dev.est.0.%parent: cpu0</dt> <dd style="width: auto;"> </dd> 
<dt><var>dev.est.%d.freq_settings</var>.</dt> 
<dd>The valid frequencies that are allowed by this CPU and their step values.</dd> 
<dt>dev.est.0.freq_settings: 2201/45000 2200/45000 2000/39581 1900/37387</dt> 
<dd>1800/34806 1700/32703 1600/30227 1500/28212 1400/25828 1300/23900 1200/21613 1100/19775 1000/17582 900/15437 800/13723</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>est%d: &lt;Enhanced SpeedStep Frequency Control&gt; on cpu%d</dt> 
<dd> <p>Indicates normal startup of this interface.</p> </dd> 
<dt>est: CPU supports Enhanced Speedstep, but is not recognized.</dt> 
 
<dt>est: cpu_vendor GenuineIntel, msr 471c471c0600471c</dt> 
 
<dt>device_attach: est%d attach returned 6</dt> 
<dd> <p>Indicates all attempts to attach to this interface have failed. This usually indicates an improper BIOS setting restricting O/S control of the CPU speeds. Consult your BIOS documentation for more details.</p> </dd>
</dl> <h2>COMPATIBILITY</h2>
<p><code>est</code> is only found on supported Intel CPUs.</p> <h2>SEE ALSO</h2>
<p>cpufreq(4)</p>
<p><cite>Intel 64 and IA-32 Architectures Software Developer Manuals, <a href="http://www.intel.com/content/www/us/en/processors/architectures-software-developer-manuals.html">http://www.intel.com/content/www/us/en/processors/architectures-software-developer-manuals.html</a>.</cite></p> <h2>AUTHORS</h2>
<p>This manual page was written by Sean Bruno &lt;<a href="mailto:sbruno@FreeBSD.org">sbruno@FreeBSD.org</a>&gt;.</p>
