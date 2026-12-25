---
title: "sensors-detect(8)"
name: "sensors-detect"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sensors-detect/"
description: "sensors-detect – detect hardware monitoring chips"
---

<p>sensors-detect – detect hardware monitoring chips</p> <h2>SYNOPSIS</h2>
<pre><code>sensors-detect [ --auto ]</code></pre><h2>DESCRIPTION</h2>
<p><b>sensors-detect</b> is an interactive program that will walk you through the process of scanning your system for various hardware monitoring chips, or sensors, supported by <b><a href="/docs/linux/man/3-libsensors/">libsensors</a></b>(3), or more generally by the lm_sensors tool suite.</p>
<p><b>sensors-detect</b> will look for the following devices, in order:</p>
<ul> <li>Sensors embedded in CPUs, south bridges and memory controllers.</li> <li>Sensors embedded in Super I/O chips.</li> <li>Hardware monitoring chips accessed through ISA I/O ports.</li> <li>Hardware monitoring chips reachable over the SMBus or more generally any I2C bus on your system.</li>
</ul>
<p>As the last two detection steps can cause trouble on some systems, they are normally not attempted if the second detection step led to the discovery of a Super I/O chip with complete hardware monitoring features. However, the user is always free to ask for all detection steps if so is his/her wish. This can be useful if a given system has more than one hardware monitoring chip. Some vendors are known to do this, most notably Asus and Tyan.</p> <h2>OPTIONS</h2>
<dl> 
<dt>--auto</dt> 
<dd>Run in automatic, non-interactive mode. Assume default answers to all questions. Note that this isn't necessarily safe as the internal logic may lead to potentially dangerous probes being attempted. See the WARNING section below.</dd> 
<dt>--stat</dt> 
<dd>Display I2C address statistics.</dd>
</dl> <h2>WARNING</h2>
<p><b>sensors-detect</b> needs to access the hardware for most of the chip detections. By definition, it doesn't know which chips are there before it manages to identify them. This means that it can access chips in a way these chips do not like, causing problems ranging from SMBus lockup to permanent hardware damage (a rare case, thankfully.)</p>
<p>The authors made their best to make the detection as safe as possible, and it turns out to work just fine in most cases, however it is impossible to guarantee that <b>sensors-detect</b> will not lock or kill a specific system. So, as a rule of thumb, you should not run <b>sensors-detect</b> on production servers, and you should not run <b>sensors-detect</b> if you can't afford replacing a random part of your system. Also, it is recommended to not force a detection step which would have been skipped by default, unless you know what you are doing.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sensors/">sensors</a></b>(1), <b><a href="/docs/linux/man/3-libsensors/">libsensors</a></b>(3)</p> <h2>AUTHOR</h2>
<p>Frodo Looijaard and Jean Delvare</p>
