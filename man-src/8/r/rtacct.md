---
title: "rtacct(8)"
name: "rtacct"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rtacct/"
description: "nstat, rtacct – network statistics tools"
---

<p>nstat, rtacct – network statistics tools</p>
 <h2>SYNOPSIS</h2>
<pre><code>Usage: nstat [ -h?vVzrnasd:t:jp ] [ PATTERN [ PATTERN ] ]
  
  Usage: rtacct [ -h?vVzrnasd:t: ] [ ListOfRealms ]</code></pre><h2>DESCRIPTION</h2>
<p><b>nstat</b> and <b>rtacct</b> are simple tools to monitor kernel SNMP counters and network interface statistics.</p>
<p><b>nstat</b> can filter kernel SNMP counters by name with one or several specified wildcards. Wildcards are case-insensitive and can include special symbols <b>?</b> and <b>*</b></p>
 <h2>OPTIONS</h2>
<p><b>-h, --help</b> Print help.</p>
<dl> 
<dt><b>-V, --version</b></dt> 
<dd>Print version.</dd> 
<dt><b>-z, --zeros</b></dt> 
<dd>Dump zero counters too. By default they are not shown.</dd> 
<dt><b>-r, --reset</b></dt> 
<dd>Reset history.</dd> 
<dt><b>-n, --nooutput</b></dt> 
<dd>Do not display anything, only update history.</dd> 
<dt><b>-a, --ignore</b></dt> 
<dd>Dump absolute values of counters. The default is to calculate increments since the previous use.</dd> 
<dt><b>-s, --noupdate</b></dt> 
<dd>Do not update history, so that the next time you will see counters including values accumulated up to this measurement.</dd> 
<dt><b>-j, --json</b></dt> 
<dd>Display results in JSON format.</dd> 
<dt><b>-p, --pretty</b></dt> 
<dd>When combined with <b>--json</b>, pretty print the output.</dd> 
<dt><b>-d, --scan &lt;INTERVAL&gt;</b></dt> 
<dd>Run in daemon mode collecting statistics. &lt;INTERVAL&gt; is the interval between measurements in seconds.</dd> 
<dt><b>-t, --interval &lt;INTERVAL&gt;</b></dt> 
<dd>Time interval to average rates. Default value is 60 seconds.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>lnstat(8)</p>
