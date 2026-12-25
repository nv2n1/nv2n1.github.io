---

title: "acpi(1)"
name: "acpi"
section: "1"
letter: "a"
url: "/docs/linux/man/1-acpi/"
description: "acpi – Shows battery status and other ACPI information"
---

<p>acpi – Shows battery status and other ACPI information</p> <h2>SYNOPSIS</h2>
<pre><code>acpi [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>acpi</b> Shows information from the /proc or the /sys filesystem, such as battery status or thermal information.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-b | --battery</b> </dt> 
<dd>show battery information</dd> 
<dt><b>-a | --ac-adapter</b> </dt> 
<dd>show ac adapter information</dd> 
<dt><b>-r | --remaining-time</b> </dt> 
<dd>show remaining time of (dis)charge</dd> 
<dt><b>-e | --end-time</b> </dt> 
<dd>show end time of (dis)charge</dd> 
<dt><b>-F | --format-time</b> </dt> 
<dd>chose the format for the end time of (dis)charge, using the syntax of <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3)</dd> 
<dt><b>-t | --thermal</b> </dt> 
<dd>show thermal information</dd> 
<dt><b>-c | --cooling</b> </dt> 
<dd>show cooling device information</dd> 
<dt><b>-V | --everything</b> </dt> 
<dd>show every device, overrides above options</dd> 
<dt><b>-s | --show-empty</b> </dt> 
<dd>show non-operational devices</dd> 
<dt><b>-i | --details</b> </dt> 
<dd>show additional details if available:</dd> 
 
<dd>* battery capacity information</dd> 
 
<dd>* temperature trip points</dd> 
<dt><b>-f | --fahrenheit</b> </dt> 
<dd>use fahrenheit as the temperature unit instead of default celsius</dd> 
<dt><b>-k | --kelvin</b> </dt> 
<dd>use kelvin as the temperature unit instead of default celsius</dd> 
<dt><b>-p | --proc</b> </dt> 
<dd>use the old /proc interface, default is the new /sys one</dd> 
<dt><b>-d | --directory &lt;dir&gt;</b> </dt> 
<dd>path to ACPI info (either /proc/acpi or /sys/class)</dd> 
<dt><b>-h | --help</b> </dt> 
<dd>display help and exit</dd> 
<dt><b>-v | --version</b> </dt> 
<dd>output version information and exit  </dd>
</dl> <h2>AUTHOR</h2>
<p>The original version of this manual page was written by Paul Telford &lt;pxt@debian.org&gt; for the <b>Debian</b> system. Newer additions were done by Michael Meskes &lt;meskes@debian.org&gt;. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU GPL.</p>
