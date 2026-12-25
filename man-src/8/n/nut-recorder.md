---
title: "nut-recorder(8)"
name: "nut-recorder"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nut-recorder/"
description: "nut-recorder – Utility to record device status and values changes"
---

<p>nut-recorder – Utility to record device status and values changes</p> <h2>SYNOPSIS</h2>
<pre><code>nut-recorder device-name [output-file]
  [interval]</code></pre><h2>DESCRIPTION</h2>
<p><b>nut-recorder</b> is an utility to record sequences from running devices (such as power failures, or any other value changes) from <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) data server, and dump it in a .seq format.</p>
<p>The .seq file can then be used by the <b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8) driver to replay the sequence.</p> <h2>OPTIONS</h2>
<p><i>device-name</i></p>
<p>Record the changes of this device. The format for this option is <i>devname[@hostname[:port]]</i>. The default hostname is &quot;localhost&quot;.</p>
<p><i>output-file</i></p>
<p>Optional. Data will be saved to this file. The default is <i>dummy-device.seq</i>.</p>
<p><i>interval</i></p>
<p>Optional. The status of the device will be checked every <i>interval</i>. The default is 5 seconds.</p> <h2>EXAMPLES</h2>
<p>To record data from <i>ups1@host1</i> every 10 seconds:</p>
 <pre>:; nut-recorder ups1@host1' ups1-output.seq 10
. . .
battery.charge: 100.0
battery.voltage: 13.9
battery.voltage.nominal: 13.6
ups.status: OL
. . .
battery.charge: 90.0
ups.status: OB
. . .</pre> <p>You can then define a dummy device in <b>ups.conf</b>(5):</p>
 <pre>[ups-test]
        driver = dummy-ups
        port = ups1-output.seq</pre> <h2>AUTHOR</h2>
<p>Arnaud Quette</p> <h2>SEE ALSO</h2> <h3>The dummy-ups driver:</h3>
<p><b><a href="/docs/linux/man/8-dummy-ups/">dummy-ups</a></b>(8)</p> <h3>The logging daemon:</h3>
<p><b><a href="/docs/linux/man/8-upslog/">upslog</a></b>(8)</p> <h3>Internet resources:</h3>
<p>The NUT (Network UPS Tools) home page: https://www.networkupstools.org/historic/v2.8.4/</p>
