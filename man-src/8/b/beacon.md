---
title: "beacon(8)"
name: "beacon"
section: "8"
letter: "b"
url: "/docs/linux/man/8-beacon/"
description: "beacon – transmit periodic messages on an AX.25 port."
---

<p>beacon – transmit periodic messages on an AX.25 port.</p> <h2>SYNOPSIS</h2>
<pre><code>beacon [-c &lt;src_call&gt;] [-d &lt;dest_call&gt;[digi ..]] [-f] [-H] [-l] [-m] [-s] [-t interval] [-v] port “message”</code></pre><h2>DESCRIPTION</h2>
<p><b>Beacon</b> transmits the message text on an AX.25 port every thirty minutes. The message is addressed to “IDENT” and is sent using the AX.25 callsign of the port specified on the command line. Typically the message text will contain spaces and/or other characters, therefore the message text should be enclosed in quotes to ensure they are passed to the <b>beacon</b> program untranslated.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Configure the source callsign for beacons. The default is to use the interface callsign.</dd> 
<dt><b>-d</b></dt> 
<dd>Configure the destination callsign for beacons. The default is “IDENT”. Optional: Digipeaters may follow, separated with spaces. Use -d &quot;DEST DIGI1 DIGI2 ..&quot;</dd> 
<dt><b>-f</b></dt> 
<dd>Do not fork into the background.</dd> 
<dt><b>-l</b></dt> 
<dd>Enables the logging of errors to the system log, the default is off.</dd> 
<dt><b>-H</b></dt> 
<dd>Start interval relative to the hour.</dd> 
<dt><b>-m</b></dt> 
<dd>Changes the destination address to “MAIL” and sends the message text once only. This option overrides any destination callsign given with the -d option.</dd> 
<dt><b>-s</b></dt> 
<dd>Sends the message text once only.</dd> 
<dt><b>-t interval</b></dt> 
<dd>The time interval between messages, the interval is given in minutes and the default is thirty minutes.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5).</p> <h2>AUTHORS</h2>
<pre>Alan Cox GW4PTS &lt;alan@cymru.net&gt;
Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;
David Brooke G6GZH &lt;db@fusk.demon.co.uk&gt;</pre>
