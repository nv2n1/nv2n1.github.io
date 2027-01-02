---
title: "sigmon(1)"
name: "sigmon"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sigmon/"
description: "sigmon – Vodafone 3G/GPRS datacard signal strength monitor"
---

<p>sigmon – Vodafone 3G/GPRS datacard signal strength monitor</p> <h2>SYNOPSIS</h2>
<pre><code>sigmon -?</code></pre><h2>OPTIONS</h2><p><b>-?</b> <br/> gives brief usage details <br/>
</p>
 <h2>DESCRIPTION</h2>
<p><b>sigmon</b> is a command line tool for monitoring the signal strength seen by a Vodafone 3G/GPRS datacard. Once started, it queries the datacard for the signal strength and displays it every 5 seconds. Use <i>Ctrl/C</i> to stop the signal strength display and exit from <b>sigmon</b></p>
 <h2>BUGS</h2>
<p><b>sigmon</b> is a simple script that assumes that the third port of the datacard is /dev/ttyUSB2. If the datacard is not the first USB device registered the script must be modified to correct the port name. Read /var/log/messages to find the correct port name.</p>
 <h2>DEPENDENCIES</h2>
<p><b>sigmon</b> requires <i>comgt</i> to be installed so that it appears in the current search path when <b>sigmon</b> is run.</p>
