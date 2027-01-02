---
title: "kissutil(1)"
name: "kissutil"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kissutil/"
description: "kissutil – KISS TNC troubleshooting and Application Interface."
---

<p>kissutil – KISS TNC troubleshooting and Application Interface.</p>

 <h2>SYNOPSIS</h2>
<pre><code>kissutil [ options ]</code></pre><h2>DESCRIPTION</h2>
<p><b>kissutil</b> can be used interactively for troubleshooting a KISS TNC. It is usable with direwolf and other generic KISS TNCs connected to a serial port. It can also be used as an application interface where each side places files in a directory for the other to process. See User Guide for more details.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h </b><i>host</i></dt> 
<dd>Hostname or IP address for a TCP KISS TNC. Default is localhost.  </dd> 
<dt><b>-p </b><i>port</i></dt> 
<dd>A number may be specified for a TCP port other than the default 8001. If not a number, it is considered to be a serial port name such as /dev/ttyS0 or COM3.  </dd> 
<dt><b>-s </b><i>speed</i></dt> 
<dd>Speed for serial port. e.g. 9600.  </dd> 
<dt><b>-o </b><i>rec-directory</i></dt> 
<dd>For each received frame, a new file is created here. It is expected that some other application will process files in this directory then delete them.  </dd> 
<dt><b>-T </b><i>format</i></dt> 
<dd>Each received frame will be preceded by a timestamp in the specified format. See strftime documentation for a description of the format string. Example: %H:%M:%S for current time in hours, minutes, seconds.  </dd> 
<dt><b>-f </b><i>xmit-directory</i></dt> 
<dd>Files in this directory are transmitted and deleted. Another application places a file here when it wants something to be transmitted.  </dd> 
<dt><b>-v </b></dt> 
<dd>Verbose - Display the KISS frames going to and from the TNC.   </dd>
</dl> <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>
