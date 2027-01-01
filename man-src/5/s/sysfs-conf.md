---
title: "sysfs.conf(5)"
name: "sysfs-conf"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sysfs-conf/"
description: "sysfs.conf, sysfs.d/*.conf – Linux sysfs attributes setting configuration files"
---

<p>sysfs.conf, sysfs.d/*.conf – Linux sysfs attributes setting configuration files</p> <h2>DESCRIPTION</h2>
<p>These configuration files are used to set <b>sysfs</b> attribute values and modify their file mode or owner, during the system boot.</p>
<p>Note that these configuration files are concerned with the <i>/sys</i> filesystem and should not be confused with the <i>/etc/sysctl.conf</i> configuration which is concerned with the <i>/proc/sys</i> filesystem instead.</p> <h2>FORMAT</h2>
<p>The syntax consists on a series of line based directives for <i>sysfs</i> attributes, those being pathnames within that filesystem, with the following format:</p>
<dl> 
<dt><i>attribute</i> = <i>value</i></dt> 
<dd>Set <i>value</i> for the <i>sysfs</i> <i>attribute</i>.</dd> 
<dt><b>mode</b> <i>attribute</i> = <i>mode</i></dt> 
<dd>Set the <i>mode</i> for the <i>sysfs</i> <i>attribute</i>. Where <i>mode</i> is any mode accepted by <b><a href="/docs/linux/man/1-chmod/">chmod</a></b>(1).</dd> 
<dt><b>owner</b> <i>attribute</i> = <i>owner</i>[:<i>group</i>]</dt> 
<dd>Set the <i>owner</i> (and/or <i>group</i>) for the <i>sysfs</i> <i>attribute</i>. Where <i>owner</i> (and/or <i>group</i>) are any specification accepted by <b><a href="/docs/linux/man/1-chown/">chown</a></b>(1).</dd>
</dl>
<p>Leading and trailing whitespace (SPACE, TAB), and whitespace around the <b>=</b> character are ignored.</p>
<p>Comments start with a <b>#</b> character until the end of line. Empty or whitespace-only lines are also ignored.</p>
<p>The <i>attribute</i> paths support <b><a href="/docs/linux/man/7-glob/">glob</a></b>(7) wildcard patterns.</p>
<p>Any <i>attribute</i> that does not exist will be warned about, but will not cause the loading to fail.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sysfs.conf</i></dt> 
<dd>The main configuration file. It gets loaded first if readable.</dd> 
<dt><i>/etc/sysfs.d/*.conf</i></dt> 
<dd>The optional configuration fragment files. These get loaded after the main configuration file, if readable, in glob order.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Always use the powersave CPU frequency governor.</p>

<pre>  devices/system/cpu/cpu0/cpufreq/scaling_governor = powersave
</pre>
<p>Use userspace CPU frequency governor and set initial speed.</p>

<pre>  devices/system/cpu/cpu0/cpufreq/scaling_governor = userspace
  devices/system/cpu/cpu0/cpufreq/scaling_setspeed = 600000
</pre>
<p>Set permissions of suspend control file.</p>

<pre>  mode power/state = 0660
  owner power/state = root:power
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-sysfs/">sysfs</a></b>(5), &lt;https://www.kernel.org/doc/Documentation/filesystems/sysfs.txt&gt;, &lt;https://www.kernel.org/doc/Documentation/ABI/stable/&gt;.</p>
