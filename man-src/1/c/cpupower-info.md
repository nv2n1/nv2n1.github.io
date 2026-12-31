---

title: "cpupower-info(1)"
name: "cpupower-info"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cpupower-info/"
description: "cpupower-info – Shows processor power related kernel or hardware configurations"
---

<p>cpupower-info – Shows processor power related kernel or hardware configurations</p> <h2>SYNOPSIS</h2>
<pre><code>cpupower info [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>cpupower info </b> shows kernel configurations or processor hardware registers affecting processor power saving policies.</p>
<p>Some options are platform wide, some affect single cores. By default values of core zero are displayed only. cpupower --cpu all cpuinfo will show the settings of all cores, see <a href="/docs/linux/man/1-cpupower/">cpupower</a>(1) how to choose specific cores.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-b</b> <b>--perf-bias</b></dt> 
<dd>Gets the current performance bias value.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Options are described in detail in:</p>
<p><a href="/docs/linux/man/1-cpupower/">cpupower</a>(1), <a href="/docs/linux/man/1-cpupower-set/">cpupower-set</a>(1)</p>
