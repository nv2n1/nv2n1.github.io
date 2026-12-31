---
title: "cnfsstat(8)"
name: "cnfsstat"
section: "8"
letter: "c"
url: "/docs/linux/man/8-cnfsstat/"
description: "cnfsstat – Show usage of CNFS buffers"
---

<p>cnfsstat – Show usage of CNFS buffers</p> <h2>SYNOPSIS</h2>
<pre><code>cnfsstat [-ahpPsv] [-c class] [-i seconds] [-l [seconds]] [-m buffer]</code></pre><h2>DESCRIPTION</h2>
<p><b>cnfsstat</b> reads <i>pathetc</i>/cycbuff.conf and <i>pathetc</i>/storage.conf to determine which CNFS buffers are available. It then reads the specified cyclic buffers and shows their usage status. <b>cnfsstat</b> can be invoked from <b>rc.news</b> if <i>docnfsstat</i> is set to true in <i>inn.conf</i>, and the result is written to <a href="/docs/linux/man/3-syslog/">syslog</a>(3).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Besides its usual output, <b>cnfsstat</b> prints the age of the oldest article in the cycbuff. You may also want to use the <b>-v</b> flag to see extended consistency checks.</dd> 
<dt><b>-c</b> <i>class</i></dt> 
<dd>Only information for the specified class is printed.</dd> 
<dt><b>-h</b></dt> 
<dd>Print usage information and exit.</dd> 
<dt><b>-i</b> <i>seconds</i></dt> 
<dd>With this option, <b>cnfsstat</b> has an initial sleep of <i>seconds</i> seconds at startup. This is useful when <b>cnfsstat</b> is started at the same time as INN, so that it can wait a little before beginning performing its checks.</dd> 
<dt><b>-l</b> [<i>seconds</i>]</dt> 
<dd>With this option, <b>cnfsstat</b> prints a status snapshot every <i>seconds</i> seconds, and only exits if an error occurs. When unspecified, the default interval is &quot;600&quot; seconds. <p>At each iteration, <b>cnfsstat</b> checks whether the <i>cycbuff.conf</i> and <i>storage.conf</i> files have been modified, and loads the new configuration if needed.</p> </dd> 
<dt><b>-m</b> <i>buffer</i></dt> 
<dd>Print information about the specified buffer in a format suitable for MRTG.</dd> 
<dt><b>-p</b></dt> 
<dd>Print an MRTG config file.</dd> 
<dt><b>-P</b></dt> 
<dd>Write PID into <i>pathrun</i>/cnfsstat.pid.</dd> 
<dt><b>-s</b></dt> 
<dd>Write output to <a href="/docs/linux/man/3-syslog/">syslog</a>(3) instead of standard output.</dd> 
<dt><b>-v</b></dt> 
<dd>Write additional information, especially about consistency checks for article storage and the <i>history</i> file.</dd>
</dl> <h2>HISTORY</h2>
<p>Written by Katsuhiro Kondou &lt;kondou@nec.co.jp&gt; for InterNetNews. Converted to POD by Julien Elie.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/5-cycbuff-conf/">cycbuff.conf</a>(5), <a href="/docs/linux/man/5-history/">history</a>(5), <a href="/docs/linux/man/5-inn-conf/">inn.conf</a>(5), <a href="/docs/linux/man/8-rc-news/">rc.news</a>(8), <a href="/docs/linux/man/5-storage-conf/">storage.conf</a>(5).</p>
