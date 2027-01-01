---
title: "madwimax(8)"
name: "madwimax"
section: "8"
letter: "m"
url: "/docs/linux/man/8-madwimax/"
description: "madwimax – driver for mobile WiMAX equipment based on Samsung CMC-730"
---

<p>madwimax – driver for mobile WiMAX equipment based on Samsung CMC-730</p> <h2>SYNOPSIS</h2>
<pre><code>madwimax [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p><b>madwimax</b> is an experimental reverse-engineered linux driver for mobile WiMAX (802.16e) devices based on Samsung CMC-730 chip. These devices are currently supported:</p>
<dl> 
<dt>•</dt> 
<dd>Samsung SWC-U200</dd> 
<dt>•</dt> 
<dd>Samsung SWC-E100</dd> 
<dt>•</dt> 
<dd>Samsung SWM-S10R (it is built in Samsung NC-10 netbook)</dd>
</dl>
<p>The driver is completely user-space. It requires libusb-1.0 and TUN/TAP driver to work.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d, --daemonize</b></dt> 
<dd>Daemonize after startup.</dd> 
<dt><b>--device</b>=<i>VID:PID</i></dt> 
<dd>Specify the USB device by <i>VID:PID</i> combination.</dd> 
<dt><b>-e</b> <i>FILE</i>, <b>--event-script</b>=<i>FILE</i></dt> 
<dd>Specify path to the event script.</dd> 
<dt><b>--exact-device</b>=<i>BUS/DEVICE</i></dt> 
<dd>Specify the exact USB <i>BUS/DEVICE</i> (use with care!).</dd> 
<dt><b>-f, --detach-dvd</b></dt> 
<dd>Detach pseudo-DVD kernel driver on startup.</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Display help.</dd> 
<dt><b>-l</b> <i>FILE</i>, <b>--log-file</b>=<i>FILE</i></dt> 
<dd>Write log to the specified <i>FILE</i> instead of the other methods.</dd> 
<dt><b>-o, --diode-off</b></dt> 
<dd>Turn off the diode (diode is turned on by default).</dd> 
<dt><b>-q, --quiet</b></dt> 
<dd>Switch off logging.</dd> 
<dt><b>-V, --version</b></dt> 
<dd>Print the program version number.</dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Increase the log level.</dd> 
<dt><b>--ssid</b>=<i>SSID</i></dt> 
<dd>Specify service set identifier, or SSID, which is a friendly name that identifies a particular 802.16e wireless network.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Success</dd> 
<dt><b>1</b></dt> 
<dd>Failure (syntax or usage error; hardware error; underlying software error; unexpected error).</dd>
</dl> <h2>BUGS</h2>
<p>See the madwimax issue tracker: ⟨http://code.google.com/p/madwimax/issues/list⟩</p> <h2>AUTHOR</h2>
<p>Written by Alexander Gordeev, &lt;mailto:lasaine@lvk.cs.msu.su&gt;</p> <h2>RESOURCES</h2>
<p>Main web site: ⟨http://code.google.com/p/madwimax/⟩</p> <h2>COPYING</h2>
<p>Copyright (C) 2008-2009 Alexander Gordeev. Free use of this software is granted under the terms of the GNU General Public License (GPL).</p>
