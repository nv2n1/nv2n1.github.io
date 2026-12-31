---
title: "ax25ipd(8)"
name: "ax25ipd"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ax25ipd/"
description: "ax25ipd – AX.25 into IP Encapsulator"
---

<p>ax25ipd – AX.25 into IP Encapsulator</p> <h2>SYNOPSIS</h2>
<pre><code>ax25ipd [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>ax25ipd</b> is an RFC1226 compliant daemon capable of providing the encapsulation necessary to send and receive AX.25 traffic across an IP transport.</p>
<p>Normally invoked as part of the boot order network initialisation, <b>ax25ipd</b> is capable of talking directly to a serial port connected tnc, or over a pipe to a linux AX.25 port. KAM DE Dual Port Kiss is also supported.</p>
<p><b>ax25ipd</b> can be run as a pure encapsulator, or as a digital repeater with a functional callsign. Destination IP addresses are determined from a hardcoded map of callsign/IP Address pairs.</p>
<p><b>ax25ipd</b> defaults to using <b>/etc/ax25/ax25ipd.conf</b> as its config file.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v,--version</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-h,--help</b></dt> 
<dd>Display a summary of the command line options.</dd> 
<dt><b>-l,--loglevel</b><i>NUM</i></dt> 
<dd>Set the logging level to NUM.</dd> 
<dt><b>-c,--configfile</b><i>FILE</i></dt> 
<dd>Use the configuration file named by FILE instead of the default.</dd> 
<dt><b>-d,--ttydevice</b><i>TTYDEV</i></dt> 
<dd>Use ttydevice instead of the configured. This is useful because on systems with unix98 PTYs the device is allocated dynamically and thus the name is not predictable.</dd> 
<dt><b>-f,--nofork</b></dt> 
<dd>Do not become a daemon. Run in foreground.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/ax25ipd.conf</p> <h2>SEE ALSO</h2>
<p><b>ax25ipd.conf</b>(5), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8).</p> <h2>BUGS</h2>
<p>Routing needs to be looked at seriously, the method of routing is a real hack, and improvements to it have only added to the hack.</p>
<p>Logging needs to be properly implemented.</p>
<p>Command line parsing needs to be properly implemented.</p>
<p><b>ax25ipd</b> should be part of the Linux AX.25 kernel support probably :-)</p> <h2>AUTHORS</h2>
<pre>Michael Westerhof &lt;Mike.Westerhof@Central.Sun.COM&gt; &lt;invalid address&gt;
Michael Durrant VE3PNX &lt;mdurrant@arcturusnetworks.com&gt;
D. Jeff Dionne VE3DJF &lt;Jeff@lnx_rpi.ee.ryerson.ca&gt;
Rob Mayfield VK5XXX/VK5ZEU &lt;mayfieldrob@mail.dec.com&gt;
Terry Dawson VK2KTJ &lt;terry@animats.net&gt;
</pre>
