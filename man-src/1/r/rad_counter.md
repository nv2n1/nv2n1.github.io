---
title: "rad_counter(1)"
name: "rad_counter"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rad_counter/"
description: "rad_counter – Query and maintain FreeRADIUS rlm_counter DB file."
---

<p>rad_counter – Query and maintain FreeRADIUS rlm_counter DB file.</p>
<p>This tool is deprecated</p>
 <h2>SYNOPSIS</h2>
<pre><code>rad_counter [--file counter_filename] [--user username] [--match &lt;regex&gt;] [--reset number] [--help] [--hours|--minutes|--seconds]</code></pre><h2>DESCRIPTION</h2>
<p><b>rad_counter</b> is a tool that can query and maintain FreeRADIUS rlm_counter DB files.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--file=</dt> 
<dd>Counter DB filename.</dd> 
<dt>--user= <i>username</i></dt> 
<dd>Information for specific user.</dd> 
<dt>--match= <i>&lt;regex&gt;</i></dt> 
<dd>Information for matching users.</dd> 
<dt>--reset= <i>number</i></dt> 
<dd>Reset counter to &lt;number&gt;. If divisor is set use it, else &lt;number&gt; means seconds.</dd> 
<dt>--help</dt> 
<dd>Show the help screen.</dd> 
<dt>--(hours | minutes | seconds)</dt> 
<dd>Specify information divisor.  </dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-radiusd/">radiusd</a>(8)</p> <h2>AUTHORS</h2>
<p>Alan DeKok &lt;aland@freeradius.org&gt;</p>
