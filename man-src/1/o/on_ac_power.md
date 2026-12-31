---

title: "on_ac_power(1)"
name: "on_ac_power"
section: "1"
letter: "o"
url: "/docs/linux/man/1-on_ac_power/"
description: "on_ac_power – test whether computer is running on AC power"
---

<p>on_ac_power – test whether computer is running on AC power</p> <h2>SYNOPSIS</h2>
<pre><code>on_ac_power</code></pre><h2>DESCRIPTION</h2>
<p><b>on_ac_power</b> checks whether the system is running on abundant power (such as AC mains, an USB charger, etc), as opposed to battery power.</p> <h2>OPTIONS</h2>
<p>None.</p> <h2>EXIT STATUS</h2>
<pre><b>0</b> (true)	System is on mains power
<b>1</b> (false)	System is not on mains power
<b>255</b> (false)	Power status could not be determined</pre> <h2>CAVEATS</h2>
<p>The vast majority of desktops and servers have no power sensors, thus they return 255 &quot;unknown&quot;; for most purposes you'd want to consider this answer to imply mains power — note that 255 evaluates as false for the shell.</p>
<p>This program currently provides only information known to the kernel; it doesn't (yet?) query userspace daemons such as nut which may provide further information.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Steve Dodd &lt;steved@loth.demon.co.uk&gt;, was updated by Thomas Hood then by Adam Borowski.</p>
