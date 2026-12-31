---

title: "mate-cpufreq-selector(1)"
name: "mate-cpufreq-selector"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mate-cpufreq-selector/"
description: "mate-cpufreq-selector – A generic command line tool to change the cpu frequency."
---

<p>mate-cpufreq-selector – A generic command line tool to change the cpu frequency.</p> <h2>SYNOPSIS</h2>
<pre><code>mate-cpufreq-selector [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>This tool is a part of the CPU Frequency Scaling Monitor Applet for the MATE Panel. It can be called from the command line when installed. <b>mate-cpufreq-selector</b> is used to adjust the CPU Frequency settings if the system supports scaling.</p>
<p>This manual page briefly documents the <b>mate-cpufreq-selector</b> command.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c NUMBER, --cpu=NUMBER</b></dt> 
<dd>Specify the CPU Number to adjust settings for. If no CPU is specified, CPU0 is assumed.</dd> 
<dt><b>-g GOVERNOR, --governor=GOVERNOR</b></dt> 
<dd>Specify a valid CPU Governor to use. (ie. conservative, ondemand, performance, powersave)</dd> 
<dt><b>-f FREQ, --frequency=FREQ</b></dt> 
<dd>Specify a CPU Frequency to set in KHz.</dd> 
<dt><b>-?, -h, --help</b></dt> 
<dd>Print standard command line options.</dd>
</dl> <h2>EXAMPLES</h2>
<p><b>mate-cpufreq-selector --cpu=1 -g powersave</b></p>
<p>Set scaling Governor &quot;Powersave&quot; on CPU1</p>
<p><b>mate-cpufreq-selector -f 1200000</b></p>
<p>Set max CPU Frequency to 1200000KHz (1.2GHz) on CPU0</p> <h2>BUGS</h2> <h3>Should you encounter any bugs, they may be reported at:</h3>
<p>http://github.com/mate-desktop/mate-applets/issues</p> <h2>AUTHORS</h2> <h3>This Man Page has been written for the MATE Desktop Environment by:</h3>
<p>Adam Erdman &lt;hekel@archlinux.info&gt; (2014)</p> <h2>HISTORY</h2> <h3>cpufreq-selector was originally written for gnome-applets by:</h3>
<p>Carlos García Campos &lt;carlosgc@gnome.org&gt; (2004)</p> <h2>SEE ALSO</h2> <h3>Further information may also be available at: http://wiki.mate-desktop.org/docs</h3>
