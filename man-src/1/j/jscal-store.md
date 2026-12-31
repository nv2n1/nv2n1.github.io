---

title: "jscal-store(1)"
name: "jscal-store"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jscal-store/"
description: "jscal-store – stores joystick calibration"
---

<p>jscal-store – stores joystick calibration</p> <h2>SYNOPSIS</h2>
<pre><code>jscal-store &lt;device-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>jscal-store</b> stores the calibration and mapping information for the given joystick device. This information can later be restored using the <b>jscal-restore</b> command.</p>
<p>An appropriate rule can be set up with udev so that any stored calibration settings are restored when the relevant device is connected. Some distributions (at least Debian, Ubuntu and Slackware) provide joystick packages which install such rules automatically.</p> <h2>FILES</h2>
<dl> 
<dt>/var/lib/joystick/joystick.state</dt> 
<dd>File used to store the calibration settings.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jscal/">jscal</a></b>(1), <b><a href="/docs/linux/man/1-jscal-restore/">jscal-restore</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>jscal-store</b> was written by Stephen Kitt.</p>
