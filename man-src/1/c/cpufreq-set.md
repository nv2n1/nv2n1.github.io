---

title: "cpufreq-set(1)"
name: "cpufreq-set"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpufreq-set/"
description: "cpufreq-set – A small tool which allows a user to modify cpufreq settings."
---

<p>cpufreq-set – A small tool which allows a user to modify cpufreq settings.</p> <h2>SYNTAX</h2>
<p>cpufreq-set [<i>options</i>]</p> <h2>DESCRIPTION</h2>
<p>cpufreq-set allows you to modify cpufreq settings without having to type e.g. &quot;/sys/devices/system/cpu/cpu0/cpufreq/scaling_set_speed&quot; all the time.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <b>--cpu</b> &lt;CPU&gt;</dt> 
<dd>number of CPU where cpufreq settings shall be modified.</dd> 
<dt><b>-d</b> <b>--min</b> &lt;FREQ&gt;</dt> 
<dd>new minimum CPU frequency the governor may select.</dd> 
<dt><b>-u</b> <b>--max</b> &lt;FREQ&gt;</dt> 
<dd>new maximum CPU frequency the governor may select.</dd> 
<dt><b>-g</b> <b>--governor</b> &lt;GOV&gt;</dt> 
<dd>new cpufreq governor.</dd> 
<dt><b>-f</b> <b>--freq</b> &lt;FREQ&gt;</dt> 
<dd>specific frequency to be set. Requires userspace governor to be available and loaded.</dd> 
<dt><b>-r</b> <b>--related</b></dt> 
<dd>modify all hardware-related CPUs at the same time</dd> 
<dt><b>-h</b> <b>--help</b></dt> 
<dd>Prints out the help screen.</dd>
</dl> <h2>REMARKS</h2>
<p>Omitting the -c or --cpu argument is equivalent to setting it to zero.</p>
<p>The -f FREQ, --freq FREQ parameter cannot be combined with any other parameter except the -c CPU, --cpu CPU parameter.</p>
<p>FREQuencies can be passed in Hz, kHz (default), MHz, GHz, or THz by postfixing the value with the wanted unit name, without any space (frequency in kHz =^ Hz * 0.001 =^ MHz * 1000 =^ GHz * 1000000).</p>
<p>On Linux kernels up to 2.6.29, the -r or --related parameter is ignored.</p> <h2>FILES</h2>
<pre><i>/sys/devices/system/cpu/cpu*/cpufreq/</i>  
<i>/proc/cpufreq</i> (deprecated) 
<i>/proc/sys/cpu/</i> (deprecated)</pre> <h2>AUTHORS</h2>
<pre>Dominik Brodowski &lt;linux@brodo.de&gt; - author 
Mattia Dongili&lt;malattia@gmail.com&gt; - first autolibtoolization</pre> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpufreq-info/">cpufreq-info</a>(1), <a href="/docs/linux/man/1-cpufreq-aperf/">cpufreq-aperf</a>(1)</p>
