---
title: "tags_demo(1)"
name: "tags_demo"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tags_demo/"
description: "tags_demo – GNURadio and UHD tags example"
---

<p>tags_demo – GNURadio and UHD tags example</p> <h2>DESCRIPTION</h2>
<p>Show source timestamps and demonstrate timed bursts on a sink.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--addr</b></dt> 
<dd>the device address in string format</dd> 
<dt><b>--rate</b></dt> 
<dd>the sample rate in samples per second (default=1000000)</dd> 
<dt><b>--freq</b></dt> 
<dd>the center frequency in Hz (defaualt=1000000)</dd> 
<dt><b>--burst</b></dt> 
<dd>the duration of each burst in seconds (defaualt=0.10000000000000001)</dd> 
<dt><b>--idle</b></dt> 
<dd>idle time between bursts in seconds (defaualt=0.050000000000000003)</dd>
</dl>
<p>The tags sink demo block will print USRP source time stamps. The tags source demo block will send bursts to the USRP sink. Look at the USRP output on a scope to see the timed bursts.</p> <h2>SEE ALSO</h2>
<p>The c++ gnuradio example programs are in /usr/bin. There are also many Python and GnuRadio Companion examples in /usr/share/gnuradio/examples/...</p>
<p>dial_tone(1) uhd_rx_nogui(1) uhd_siggen(1) uhd_siggen_gui(1)</p>
