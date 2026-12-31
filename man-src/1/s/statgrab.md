---

title: "statgrab(1)"
name: "statgrab"
section: "1"
letter: "s"
url: "/docs/linux/man/1-statgrab/"
description: "statgrab – sysctl-style interface to system statistics"
---

<p>statgrab – sysctl-style interface to system statistics</p> <h2>SYNOPSIS</h2>
<pre><code>statgrab
[OPTION]... [STAT]...</code></pre><h2>DESCRIPTION</h2>
<p><b>statgrab</b> provides a sysctl-style interface to all the system statistics available through libstatgrab. This is useful for applications that don't want to make library calls, but still want to access the statistics.</p>
<p>An example of such an application is mrtg, for which scripts are provided to generate configuration files.</p> <h2>OPTIONS</h2>
<p>The following options are supported.</p>
<dl> 
<dt><b>-l</b></dt> 
<dd>Linux sysctl-style output (default)</dd> 
<dt><b>-b</b></dt> 
<dd>BSD sysctl-style output</dd> 
<dt><b>-m</b></dt> 
<dd>MRTG-compatible output</dd> 
<dt><b>-u</b></dt> 
<dd>Plain output (only show values)</dd> 
<dt><b>-n</b></dt> 
<dd>Display cumulative stats once (default)</dd> 
<dt><b>-s</b></dt> 
<dd>Display stat differences repeatedly</dd> 
<dt><b>-o</b></dt> 
<dd>Display stat differences once</dd> 
<dt><b>-t</b> <i>DELAY</i></dt> 
<dd>When repeating, wait DELAY seconds between updates (default 1)</dd> 
<dt><b>-p</b></dt> 
<dd>Display CPU usage differences as percentages rather than absolute values</dd> 
<dt><b>-f</b> <i>FACTOR</i></dt> 
<dd>Display floating-point values as integers scaled by FACTOR</dd> 
<dt><b>-K</b></dt> 
<dd>Display byte counts in kibibytes</dd> 
<dt><b>-M</b></dt> 
<dd>Display byte counts in mebibytes</dd> 
<dt><b>-G</b></dt> 
<dd>Display byte counts in gibibytes</dd>
</dl>
<p>If no <b>STAT</b> options are given, all will be displayed. Specify 'STAT.' to display all statistics starting with that prefix.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-statgrab-make-mrtg-config/">statgrab-make-mrtg-config</a></b>(1) <b><a href="/docs/linux/man/1-statgrab-make-mrtg-index/">statgrab-make-mrtg-index</a></b>(1) <b><a href="/docs/linux/man/1-saidar/">saidar</a></b>(1) <b><a href="/docs/linux/man/3-statgrab/">statgrab</a></b>(3)</p> <h2>AUTHORS</h2>
<p>This man page was derived from the man page written by Bartosz Fenski for the Debian GNU/Linux distribution.</p> <h2>WEBSITE</h2>
<p>⟨https://libstatgrab.org/⟩</p>
