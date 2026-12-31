---

title: "jscal-restore(1)"
name: "jscal-restore"
section: "1"
letter: "j"
url: "/docs/linux/man/1-jscal-restore/"
description: "jscal-restore – restores joystick calibration"
---

<p>jscal-restore – restores joystick calibration</p> <h2>SYNOPSIS</h2>
<pre><code>jscal-restore &lt;device-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>jscal-restore</b> restores the calibration and mapping information for the given joystick device, previously stored by the <b>jscal-store</b> command.</p>
<p>An appropriate rule can be set up with udev so that any stored calibration settings are restored when the relevant device is connected. Some distributions (at least Debian, Ubuntu and Slackware) provide joystick packages which install such rules automatically.</p> <h2>FILES</h2>
<dl> 
<dt>/var/lib/joystick/joystick.state</dt> 
<dd>File used to store the calibration settings.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-jscal/">jscal</a></b>(1), <b><a href="/docs/linux/man/1-jscal-store/">jscal-store</a></b>(1).</p> <h2>AUTHOR</h2>
<p><b>jscal-restore</b> was written by Stephen Kitt.</p>
