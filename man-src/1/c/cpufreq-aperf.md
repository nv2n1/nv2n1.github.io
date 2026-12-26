---

title: "cpufreq-aperf(1)"
name: "cpufreq-aperf"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpufreq-aperf/"
description: "cpufreq-aperf – Calculates the average frequency over a time period"
---

<p>cpufreq-aperf – Calculates the average frequency over a time period</p> <h2>SYNTAX</h2>
<p>cpufreq-aperf [<i>options</i>]</p> <h2>DESCRIPTION</h2>
<p>On latest processors exist two MSR registers referred to as: <br/> - MPERF increasing with maximum (P0) frequency in C0 <br/> - APERF increasing with current/actual frequency in C0</p>
<p>From this information the average frequency over a time period can be calculated and this is what this tool does.</p>
<p>A nice falloff feature beside the average frequency is the time a processor core remained in C0 (working state) or any CX (sleep state) processor sleep state during the measured time period. This information can be determined from the fact that MPERF only increases in C0 state.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <b>--cpu</b> &lt;<i>CPU</i>&gt;</dt> 
<dd>The &lt;<i>CPU</i>&gt; core to measure - default all cores.</dd> 
<dt><b>-i</b> <b>--interval</b> &lt;<i>seconds</i>&gt;</dt> 
<dd>Refresh rate - default 1 second.</dd> 
<dt><b>-o</b> <b>--once</b></dt> 
<dd>Exit after one interval.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Prints the available options.</dd>
</dl> <h2>REMARKS</h2>
<p>The msr driver must be loaded for this command to work.</p> <h2>AUTHORS</h2>
<pre>Thomas Renninger &lt;trenn@suse.de&gt;</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpufreq-set/">cpufreq-set</a>(1), <a href="/docs/linux/man/1-cpufreq-info/">cpufreq-info</a>(1)</p>
