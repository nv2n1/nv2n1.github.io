---

title: "collectd-nagios(1)"
name: "collectd-nagios"
section: "1"
letter: "c"
url: "/docs/linux/man/1-collectd-nagios/"
description: "collectd-nagios – Nagios plugin for querying collectd"
---

<p>collectd-nagios – Nagios plugin for querying collectd</p> <h2>SYNOPSIS</h2>
<pre><code>collectd-nagios -s socket -n value_spec -H hostname [options]</code></pre><h2>DESCRIPTION</h2>
<p>This small program is the glue between collectd and nagios. collectd collects various performance statistics which it provides via the &quot;unixsock plugin&quot;, see <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5). This program is called by Nagios, connects to the UNIX socket and reads the values from collectd. It then returns <b>OKAY</b>, <b>WARNING</b> or <b>CRITICAL</b> depending on the values and the ranges provided by Nagios.</p> <h2>ARGUMENTS AND OPTIONS</h2>
<p>The following arguments and options are required and understood by collectd-nagios. The order of the arguments generally doesn't matter, as long as no argument is passed more than once.</p>
<dl> 
<dt><b>-s</b> <i>socket</i></dt> 
<dd>Path of the UNIX socket opened by collectd's &quot;unixsock plugin&quot;.</dd> 
<dt><b>-n</b> <i>value_spec</i></dt> 
<dd>The value to read from collectd. The argument is in the form &quot;plugin[-instance]/type[-instance]&quot;.</dd> 
<dt><b>-H</b> <i>hostname</i></dt> 
<dd>Hostname to query the values for.</dd> 
<dt><b>-d</b> <i>data_source</i></dt> 
<dd>Each <i>value_spec</i> may be made of multiple &quot;data sources&quot;. With this option you can select one or more data sources. To select multiple data sources simply specify this option again. If multiple data sources are examined they are handled according to the consolidation function given with the <b>-g</b> option.</dd> 
<dt><b>-g</b> <b>none</b><i>|</i><b>average</b><i>|</i><b>sum</b></dt> 
<dd>When multiple data sources are selected from a value spec, they can be handled differently depending on this option. The values of the following meaning:</dd>
</dl> <dl> 
<dt><b>none</b></dt> 
<dd>No consolidation if done and the warning and critical regions are applied to each value independently.</dd> 
<dt><b>average</b></dt> 
<dd>The warning and critical ranges are applied to the average of all values.</dd> 
<dt><b>sum</b></dt> 
<dd>The warning and critical ranges are applied to the sum of all values.</dd> 
<dt><b>percentage</b></dt> 
<dd>The warning and critical ranges are applied to the ratio (in percent) of the first value and the sum of all values. A warning is returned if the first value is not defined or if all values sum up to zero.</dd>
</dl> 
<dl> 
<dt><b>-c</b> <i>range</i></dt> 
 
<dt><b>-w</b> <i>range</i></dt> 
<dd>Set the critical (<b>-c</b>) and warning (<b>-w</b>) ranges. These options mostly follow the normal syntax of Nagios plugins. The general format is &quot;<i>min</i><b>:</b><i>max</i>&quot;. If a value is smaller than <i>min</i> or bigger than <i>max</i>, a <i>warning</i> or <i>critical</i> status is returned, otherwise the status is <i>success</i>. <p>The tilde sign (<b>~</b>) can be used to explicitly specify infinity. If <b>~</b> is used as a <i>min</i> value, negative infinity is used. In case of <i>max</i>, it is interpreted as positive infinity.</p> <p>If the first character of the <i>range</i> is the at sign (<b>@</b>), the meaning of the range will be inverted. I. e. all values <i>within</i> the range will yield a <i>warning</i> or <i>critical</i> status, while all values <i>outside</i> the range will result in a <i>success</i> status.</p> <p><i>min</i> (and the colon) may be omitted, <i>min</i> is then assumed to be zero. If <i>max</i> (but not the trailing colon) is omitted, <i>max</i> is assumed to be positive infinity.</p> </dd> 
<dt><b>-m</b></dt> 
<dd>If this option is given, &quot;Not a Number&quot; (NaN) is treated as <i>critical</i>. By default, the <i>none</i> consolidation reports NaNs as <i>warning</i>. Other consolidations simply ignore NaN values.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>As usual for Nagios plugins, this program writes a short, one line status message to STDOUT and signals success or failure with its return value. It exits with a return value of <b>0</b> for <i>success</i>, <b>1</b> for <i>warning</i> and <b>2</b> for <i>critical</i>. If the values are not available or some other error occurred, it returns <b>3</b> for <i>unknown</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-collectd/">collectd</a></b>(1), <b><a href="/docs/linux/man/5-collectd-conf/">collectd.conf</a></b>(5), <b><a href="/docs/linux/man/5-collectd-unixsock/">collectd-unixsock</a></b>(5), &lt;http://nagios.org/&gt;</p> <h2>AUTHOR</h2>
<p>Florian Forster &lt;octo at collectd.org&gt;</p>
