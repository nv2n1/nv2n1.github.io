---
title: "ndctl-monitor(1)"
name: "ndctl-monitor"
section: "1"
letter: "n"
url: "/docs/linux/man/1-ndctl-monitor/"
description: "ndctl-monitor – Monitor the smart events of nvdimm objects"
---

<p>ndctl-monitor – Monitor the smart events of nvdimm objects</p> <h2>SYNOPSIS</h2>
<pre><code>ndctl monitor [&lt;options&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>Ndctl monitor is used for monitoring the smart events of nvdimm objects and dumping the json format notifications to syslog, standard output or a logfile.</p>
<p>The objects to monitor and smart events to notify can be selected by setting options and/or configuration files with .conf suffix under /etc/ndctl.conf.d</p>
<p>Both, the values in configuration file and in options will work. If there is a conflict, the values in options will override the values in the configuration file. Any updated values in the configuration file will take effect only after the monitor process is restarted.</p> <h2>EXAMPLES</h2>
<p>Run a monitor as a daemon to monitor DIMMs on bus &quot;nfit_test.1&quot;</p>

<pre>ndctl monitor --bus=nfit_test.1 --daemon</pre>
<p>Run a monitor as a one-shot command and output the notifications to /var/log/ndctl.log</p>

<pre>ndctl monitor --log=/var/log/ndctl.log</pre>
<p>Run a monitor daemon as a system service</p>

<pre>systemctl start ndctl-monitor.service</pre> <h2>OPTIONS</h2>
<p>-b, --bus=</p>
<p>A bus id number, or a provider string (e.g. &quot;ACPI.NFIT&quot;). Restrict the operation to the specified bus(es). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --bus option at all.</p>
<p>-d, --dimm=</p>
<p>A <i>nmemX</i> device name, or a dimm id number. Restrict the operation to the specified dimm(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --dimm option at all.</p>
<p>-r, --region=</p>
<p>A <i>regionX</i> device name, or a region id number. Restrict the operation to the specified region(s). The keyword <i>all</i> can be specified to indicate the lack of any restriction, however this is the same as not supplying a --region option at all.</p>
<p>-n, --namespace=</p>
<p>A <i>namespaceX.Y</i> device name, or namespace region plus id tuple <i>X.Y</i>.</p>
<p>-l, --log=</p>
<p>Send log messages to the specified destination.</p>
<p>•&quot;&lt;file&gt;&quot;: Send log messages to specified &lt;file&gt;. When fopen() is not able to open &lt;file&gt;, log messages will be forwarded to syslog.</p>

<p>•&quot;syslog&quot;: Send messages to syslog.</p>

<p>•&quot;standard&quot;: Send messages to standard output.</p> <p>The default log destination is <i>syslog</i> if &quot;--daemon&quot; is specified, otherwise <i>standard</i>. Note that standard and relative path for &lt;file&gt; will not work if &quot;--daemon&quot; is specified.</p>
<p>-c, --config-file=</p>
<p>Provide the config file(s) to use. This overrides the default config typically found in /etc/ndctl.conf.d</p>
<p>--daemon</p>
<p>Run a monitor as a daemon.</p>
<p>-D, --dimm-event=</p>
<p>Name of an smart health event from the following:</p>
<p>•&quot;dimm-spares-remaining&quot;: Spare Blocks Remaining value has gone below the pre-programmed threshold.</p>

<p>•&quot;dimm-media-temperature&quot;: NVDIMM Media temperature value has gone above the pre-programmed threshold.</p>

<p>•&quot;dimm-controller-temperature&quot;: NVDIMM Controller temperature value has gone above the pre-programmed threshold.</p>

<p>•&quot;dimm-health-state&quot;: NVDIMM Normal Health Status has changed</p>

<p>•&quot;dimm-unclean-shutdown&quot;: NVDIMM Last Shutdown Status was a unclean shutdown.</p> <p>The monitor will attempt to enable the alarm control bits for all specified events.</p>
<p>-p, --poll=</p>
<p>Poll and report status/event every &lt;n&gt; seconds.</p>
<p>-u, --human</p>
<p>Output monitor notification as human friendly json format instead of the default machine friendly json format.</p>
<p>-v, --verbose</p>
<p>Emit extra debug messages to log.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2018, FUJITSU LIMITED. License GPLv2: GNU GPL version 2 <i></i> &lt;http://gnu.org/licenses/gpl.html&gt;. This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-ndctl-list/">ndctl-list</a>(1), ndctl-inject-smart(1)</p>
