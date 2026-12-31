---

title: "cpupower(1)"
name: "cpupower"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpupower/"
description: "cpupower – Shows and sets processor power related values"
---

<p>cpupower – Shows and sets processor power related values</p> <h2>SYNOPSIS</h2>
<p>cpupower [ -c cpulist ] &lt;command&gt; [ARGS]</p><p>cpupower -v|--version</p><p>cpupower -h|--help</p><h2>DESCRIPTION</h2>
<p><b>cpupower </b> is a collection of tools to examine and tune power saving related features of your processor.</p>
<p>The manpages of the commands (cpupower-&lt;command&gt;(1)) provide detailed descriptions of supported features. Run <b>cpupower help</b> to get an overview of supported commands.</p>
 <h2>Options</h2>
<p>--help, -h</p>
<p>Shows supported commands and general usage.</p>
<p>--cpu cpulist, -c cpulist</p>
<p>Only show or set values for specific cores. This option is not supported by all commands, details can be found in the manpages of the commands.</p><p>Some commands access all cores (typically the *-set commands), some only the first core (typically the *-info commands) by default.</p>
<p>The syntax for &lt;cpulist&gt; is based on how the kernel exports CPU bitmasks via sysfs files. Some examples:</p> <dl> 
<dt>Input</dt> 
<dd>Equivalent to</dd> 
<dt>all</dt> 
<dd>all cores</dd> 
<dt>0-3</dt> 
<dd>0,1,2,3</dd> 
<dt>0-7:2</dt> 
<dd>0,2,4,6</dd> 
<dt>1,3,5-7</dt> 
<dd>1,3,5,6,7</dd> 
<dt>0-3:2,8-15:4</dt> 
<dd>0,2,8,12	</dd>
</dl> <p>--version, -v</p>
<p>Print the package name and version number.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cpupower-set/">cpupower-set</a>(1), <a href="/docs/linux/man/1-cpupower-info/">cpupower-info</a>(1), <a href="/docs/linux/man/1-cpupower-idle-info/">cpupower-idle-info</a>(1), <a href="/docs/linux/man/1-cpupower-idle-set/">cpupower-idle-set</a>(1), <a href="/docs/linux/man/1-cpupower-frequency-set/">cpupower-frequency-set</a>(1), <a href="/docs/linux/man/1-cpupower-frequency-info/">cpupower-frequency-info</a>(1), <a href="/docs/linux/man/1-cpupower-monitor/">cpupower-monitor</a>(1), powertop(1)</p> <h2>AUTHORS</h2>
<pre>--perf-bias parts written by Len Brown &lt;len.brown@intel.com&gt;
Thomas Renninger &lt;trenn@suse.de&gt;</pre>
