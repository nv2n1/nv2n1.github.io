---
title: "sensors-conf-convert(8)"
name: "sensors-conf-convert"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sensors-conf-convert/"
description: "sensors-conf-convert – sensors configuration conversion"
---

<p>sensors-conf-convert – sensors configuration conversion</p>
 <h2>SYNOPSIS</h2>
<pre><code>sensors-conf-convert &lt; /etc/sensors.conf &gt;
    /etc/sensors3.conf</code></pre><h2>DESCRIPTION</h2>
<p>The purpose of the <b>sensors-conf-convert</b> tool is to convert <i>sensors.conf</i> from the lm_sensors version 2 format to the lm_sensors version 3 format.</p>
<p>The old configuration file is read from the standard input and the new one is written to the standard output.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-sensors/">sensors</a></b>(1), <b><a href="/docs/linux/man/3-libsensors/">libsensors</a></b>(3)</p>
 <h2>AUTHOR</h2>
<p>Jean Delvare</p>
