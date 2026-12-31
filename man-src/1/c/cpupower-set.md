---

title: "cpupower-set(1)"
name: "cpupower-set"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpupower-set/"
description: "cpupower-set – Set processor power related kernel or hardware configurations"
---

<p>cpupower-set – Set processor power related kernel or hardware configurations</p> <h2>SYNOPSIS</h2>
<pre><code>cpupower set [ -b VAL | -e POLICY | -m MODE | -t BOOL ]</code></pre><h2>DESCRIPTION</h2>
<p><b>cpupower set </b> sets kernel configurations or directly accesses hardware registers affecting processor power saving policies.</p>
<p>Some options are platform wide, some affect single cores. By default values are applied on all cores. How to modify single core configurations is described in the <a href="/docs/linux/man/1-cpupower/">cpupower</a>(1) manpage in the --cpu option section. Whether an option affects the whole system or can be applied to individual cores is described in the Options sections.</p>
<p>Use <b>cpupower info </b> to read out current settings and whether they are supported on the system at all.</p>
 <h2>OPTIONS</h2>
<p>--perf-bias, -b</p>
<p>Sets a register on supported Intel processore which allows software to convey its policy for the relative importance of performance versus energy savings to the processor.</p><p>The range of valid numbers is 0-15, where 0 is maximum performance and 15 is maximum energy efficiency.</p>
<p>The processor uses this information in model-specific ways when it must select trade-offs between performance and energy efficiency.</p>
<p>This policy hint does not supersede Processor Performance states (P-states) or CPU Idle power states (C-states), but allows software to have influence where it would otherwise be unable to express a preference.</p>
<p>For example, this setting may tell the hardware how aggressively or conservatively to control frequency in the &quot;turbo range&quot; above the explicitly OS-controlled P-state frequency range. It may also tell the hardware how aggressively it should enter the OS requested C-states.</p>
<p>This option can be applied to individual cores only via the --cpu option, <a href="/docs/linux/man/1-cpupower/">cpupower</a>(1).</p>
<p>Setting the performance bias value on one CPU can modify the setting on related CPUs as well (for example all CPUs on one socket), because of hardware restrictions. Use <b>cpupower -c all info -b</b> to verify.</p>
<p>This options needs the msr kernel driver (CONFIG_X86_MSR) loaded.</p> 
<p>--epp, -e</p>
<p>Sets the energy performance policy preference on supported Intel or AMD processors which use the Intel or AMD P-State cpufreq driver respectively.</p><p>Available policies can be found with <b>cat /sys/devices/system/cpu/cpufreq/policy0/energy_performance_available_preferences</b> :</p>
<p>default performance balance_performance balance_power power</p>
 
<p>--amd-pstate-mode, -m</p>
<p>Sets the AMD P-State mode for supported AMD processors. Available modes are &quot;active&quot;, &quot;guided&quot; or &quot;passive&quot;.</p><p>Refer to the AMD P-State kernel documentation for further information.</p>
 
<p>--turbo-boost, --boost, -t</p>
<p>This option is used to enable or disable the boost feature on supported Intel and AMD processors, and other boost supported systems. (The --boost option is an alias for the --turbo-boost option)</p><p>This option takes as parameter either <b>1</b> to enable, or <b>0</b> to disable the feature.</p>
  <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpupower-info/">cpupower-info</a>(1), <a href="/docs/linux/man/1-cpupower-monitor/">cpupower-monitor</a>(1), powertop(1)</p> <h2>AUTHORS</h2>
<pre>--perf-bias parts written by Len Brown &lt;len.brown@intel.com&gt;
Thomas Renninger &lt;trenn@suse.de&gt;</pre>
