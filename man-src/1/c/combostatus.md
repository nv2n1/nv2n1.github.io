---
title: "combostatus(1)"
name: "combostatus"
section: "1"
letter: "c"
url: "/docs/linux/man/1-combostatus/"
description: "combostatus – Xymon combination test tool"
---

<p>combostatus – Xymon combination test tool</p> <h2>SYNOPSIS</h2>
<pre><code>combostatus --help
combostatus --version
combostatus [--debug] [--quiet]</code></pre><h2>DESCRIPTION</h2>
<p><b>combostatus</b> is a Xymon extension script that runs on the Xymon server. It combines the results of one or more of the normal Xymon test results into a combined test result, using standard arithmetic og logical operators.</p>
<p>The resulting tests are sent to the Xymon display server as any normal test - so all of the standard Xymon functions (history, statistics etc.) are available for the combined tests.</p>
<p>The tool was born from the need to monitor systems with built-in redundancy and automatic failover - e.g. load-balanced web servers. But other uses are possible.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--error-colors=COLOR[,COLOR]</dt> 
<dd>Specify which colors trigger an error status. By default only a &quot;red&quot; status counts as an error color - all other colors, including yellow, will count as &quot;green&quot; when evaluating the combined status. COLOR is &quot;red&quot;, &quot;yellow&quot;, &quot;blue&quot;, &quot;purple&quot; or &quot;clear&quot;.  </dd> 
<dt>--quiet</dt> 
<dd>Normally, the test status sent by combostatus includes information about the underlying test results used to determine the current value of the combined test. &quot;--quiet&quot; eliminates this information from the test status page.  </dd> 
<dt>--debug</dt> 
<dd>Provide debugging output for use in troubleshooting problems with combostatus.  </dd> 
<dt>--no-update</dt> 
<dd>Don't send any status messages - instead, the result of the combotests is simply dumped to stdout. Useful for debugging.   </dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>$XYMONHOME/etc/combo.cfg</dt> 
<dd>Configuration file for combostatus, where the combined tests are defined</dd> 
<dt>$XYMONHOME/etc/tasks.cfg</dt> 
<dd>Configuration file controlling when combostatus is run.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>combo.cfg(5), hosts.cfg(5), xymonserver.cfg(5), tasks.cfg(5)</p>
