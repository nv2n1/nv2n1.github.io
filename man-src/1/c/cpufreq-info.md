---

title: "cpufreq-info(1)"
name: "cpufreq-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpufreq-info/"
description: "cpufreq-info – Utility to retrieve cpufreq kernel information"
---

<p>cpufreq-info – Utility to retrieve cpufreq kernel information</p> <h2>SYNTAX</h2>
<p>cpufreq-info [<i>options</i>]</p> <h2>DESCRIPTION</h2>
<p>A small tool which prints out cpufreq information helpful to developers and interested users.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <b>--cpu</b> &lt;<i>CPU</i>&gt;</dt> 
<dd>&lt;<i>CPU</i>&gt; number which information shall be determined about.</dd> 
<dt><b>-e</b> <b>--debug</b></dt> 
<dd>Prints out debug information.</dd> 
<dt><b>-f</b> <b>--freq</b></dt> 
<dd>Get frequency the CPU currently runs at, according to the cpufreq core.</dd> 
<dt><b>-w</b> <b>--hwfreq</b></dt> 
<dd>Get frequency the CPU currently runs at, by reading it from hardware (only available to root).</dd> 
<dt><b>-l</b> <b>--hwlimits</b></dt> 
<dd>Determine the minimum and maximum CPU frequency allowed.</dd> 
<dt><b>-d</b> <b>--driver</b></dt> 
<dd>Determines the used cpufreq kernel driver.</dd> 
<dt><b>-p</b> <b>--policy</b></dt> 
<dd>Gets the currently used cpufreq policy.</dd> 
<dt><b>-g</b> <b>--governors</b></dt> 
<dd>Determines available cpufreq governors.</dd> 
<dt><b>-a</b> <b>--related-cpus</b></dt> 
<dd>Determines which CPUs run at the same hardware frequency.</dd> 
<dt><b>-a</b> <b>--affected-cpus</b></dt> 
<dd>Determines which CPUs need to have their frequency coordinated by software.</dd> 
<dt><b>-s</b> <b>--stats</b></dt> 
<dd>Shows cpufreq statistics if available.</dd> 
<dt><b>-y</b> <b>--latency</b></dt> 
<dd>Determines the maximum latency on CPU frequency changes.</dd> 
<dt><b>-o</b> <b>--proc</b></dt> 
<dd>Prints out information like provided by the /proc/cpufreq interface in 2.4. and early 2.6. kernels.</dd> 
<dt><b>-m</b> <b>--human</b></dt> 
<dd>human-readable output for the -f, -w, -s and -y parameters.</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Prints out the help screen.</dd>
</dl> <h2>REMARKS</h2>
<p>You can't specify more than one of the output specific options -o -e -a -g -p -d -l -w -f -y.</p>
<p>You also can't specify the -o option combined with the -c option.</p> <h2>FILES</h2>
<pre><i>/sys/devices/system/cpu/cpu*/cpufreq/</i>  
<i>/proc/cpufreq</i> (deprecated) 
<i>/proc/sys/cpu/</i> (deprecated)</pre> <h2>AUTHORS</h2>
<pre>Dominik Brodowski &lt;linux@brodo.de&gt; - author 
Mattia Dongili&lt;malattia@gmail.com&gt; - first autolibtoolization</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpufreq-set/">cpufreq-set</a>(1), <a href="/docs/linux/man/1-cpufreq-aperf/">cpufreq-aperf</a>(1)</p>
