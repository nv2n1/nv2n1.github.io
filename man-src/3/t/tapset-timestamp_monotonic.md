---
title: "tapset::timestamp_monotonic(3)"
name: "tapset-timestamp_monotonic"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-timestamp_monotonic/"
description: "tapset::timestamp_monotonic – systemtap timestamp_monotonic tapset"
---

<p>tapset::timestamp_monotonic – systemtap timestamp_monotonic tapset</p>
 <h2>DESCRIPTION</h2>
<dl> 
<dt><b>cpu_clock_ns</b></dt> 
<dd>Number of nanoseconds on the given cpu's clock</dd>
<dd>See <i>function::cpu_clock_ns</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cpu_clock_us</b></dt> 
<dd>Number of microseconds on the given cpu's clock</dd>
<dd>See <i>function::cpu_clock_us</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cpu_clock_ms</b></dt> 
<dd>Number of milliseconds on the given cpu's clock</dd>
<dd>See <i>function::cpu_clock_ms</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>cpu_clock_s</b></dt> 
<dd>Number of seconds on the given cpu's clock</dd>
<dd>See <i>function::cpu_clock_s</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>local_clock_ns</b></dt> 
<dd>Number of nanoseconds on the local cpu's clock</dd>
<dd>See <i>function::local_clock_ns</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>local_clock_us</b></dt> 
<dd>Number of microseconds on the local cpu's clock</dd>
<dd>See <i>function::local_clock_us</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>local_clock_ms</b></dt> 
<dd>Number of milliseconds on the local cpu's clock</dd>
<dd>See <i>function::local_clock_ms</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>local_clock_s</b></dt> 
<dd>Number of seconds on the local cpu's clock</dd>
<dd>See <i>function::local_clock_s</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>ktime_get_ns</b></dt> 
<dd>Number of nanoseconds since boot</dd>
<dd>See <i>function::ktime_get_ns</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::cpu_clock_ns</i>(3stap), <i>function::cpu_clock_us</i>(3stap), <i>function::cpu_clock_ms</i>(3stap), <i>function::cpu_clock_s</i>(3stap), <i>function::local_clock_ns</i>(3stap), <i>function::local_clock_us</i>(3stap), <i>function::local_clock_ms</i>(3stap), <i>function::local_clock_s</i>(3stap), <i>function::ktime_get_ns</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
