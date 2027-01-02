---
title: "aclients(1)"
name: "aclients"
section: "1"
letter: "a"
url: "/docs/linux/man/1-aclients/"
description: "aclients – Test program for side-by-side TNC performance comparison."
---

<p>aclients – Test program for side-by-side TNC performance comparison.</p>

 <h2>SYNOPSIS</h2>
<p>aclients tnc ...</p><p>Each tnc reference is a port, =, and a description.</p><h2>DESCRIPTION</h2>
<p><b>aclients</b> is used to compare how well different TNCs decode AS.25 frames. The port can be a serial port name, host_name:tcp_port, ip_addr:port, or simply tcp_port.</p>

 <h2>OPTIONS</h2>
<p>None.</p>

 <h2>EXAMPLES</h2>
<p><b>aclients /dev/ttyS0=KPC3+ /dev/ttyUSB0=D710A 8000=DireWolf 192.168.1.64:8002=other</b></p>
<p>Serial port /dev/ttyS0 is connected to a KPC3+ with monitor mode turned on.</p>
<p>Serial port /dev/ttyUSB0 is connected to a TM-D710A with monitor mode turned on.</p>
<p>The Dire Wolf software TNC is available on network port 8000.</p>
<p>Some other software TNC is available on network port 8002 on host 192.168.1.64.</p>
<p>Packets from each are displayed in columns so it is easy to see how well each decodes the received signals.</p>
<p>The &quot;Receive Performance&quot; section of the <b>User Guide</b> contains some complete examples of how to set up tests and the results.</p>

 <h2>SEE ALSO</h2>
<p>More detailed information is in the PDF files at https://github.com/wb2osz/direwolf/tree/master/doc/.</p>
<p>Applications in this package: aclients, atest, decode_aprs, direwolf, gen_packets, kissutil, ll2utm, log2gpx, text2tt, tt2text, utm2ll</p>
