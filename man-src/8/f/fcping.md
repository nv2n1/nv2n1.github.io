---
title: "fcping(8)"
name: "fcping"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fcping/"
description: "fcping – Fibre Channel Ping (ELS ECHO) tool"
---

<p>fcping – Fibre Channel Ping (ELS ECHO) tool</p> <h2>SYNOPSIS</h2>
<p>fcping [-fqx] [ -i interval ] [ -c count ] [ -s size ] -h source target</p><p>source = interface | MAC | WWPN | FC-ID</p><p>target = -P WWPN | -N WWPN | -F FC-ID</p><h2>DESCRIPTION</h2>
<p>The <b>fcping</b> command performs the Fibre Channel FC-LS-2 ECHO ELS command and displays the reply. The max payload for <b>fcping</b> is 2108 bytes. When no <b>-c</b> is given, <b>fcping</b> will continue until user interrupts.</p> <h2>OPTIONS</h2>
<p><b>-f</b></p>
<p>Flood ping</p>
<p><b>-q</b></p>
<p>Quiet! just print summary</p>
<p><b>-x</b></p>
<p>Hex dump of responses</p>
<p><b>-i</b> <i>interval</i></p>
<p>Wait <i>interval</i> seconds between each ping</p>
<p><b>-c</b> <i>count</i></p>
<p>Stop after sending <i>count</i> pings</p>
<p><b>-h</b> <i>source</i></p>
<p>Source is <i>interface</i> like ethX, <i>MAC</i> address, <i>WWPN</i>, or <i>FC-ID</i></p>
<p><b>-s</b> <i>size</i></p>
<p>Byte-length of ping request payload (max 2108)</p>
<p><b>-F</b> <i>FC-ID</i></p>
<p>Destination port ID</p>
<p><b>-P</b> <i>WWPN</i></p>
<p>Destination world-wide port name</p>
<p><b>-N</b> <i>WWNN</i></p>
<p>Destination world-wide node name</p> <h2>EXAMPLES</h2>
<p>Sends ELS ECHO to Port FC-ID 0xbf0027 from interface n0.170 with max 3 pings.</p>
 <pre>fcping -c 3 -h n0.170 -F 0xbf0027</pre>  <pre>sending echo to 0xBF0027
echo    1 accepted                       16.170 ms
echo    2 accepted                        7.053 ms
echo    3 accepted                        6.803 ms
3 frames sent, 3 received 0 errors, 0.000% loss, avg. rt time 10.009 ms</pre> <p>Sends ELS ECHO to WWNN 0x1000001B213C9DDA from interface n0.170 with max 3 pings and payload size 1500 bytes</p>
 <pre>fcping -c 3 -h n0.170 -s 1500 -N 0x1000001B213C9DDA</pre>  <pre>sending echo to 0xBF0027
echo    1 accepted                        6.597 ms
echo    2 accepted                        6.925 ms
echo    3 accepted                       12.419 ms
3 frames sent, 3 received 0 errors, 0.000% loss, avg. rt time 8.647 ms</pre> <p>Sends ELS ECHO to WWNN 0x1000001B213C9DDA from interface n0.170 continuously with payload of 32 bytes and hex-dump the reply to the screen</p>
 <pre>fcping -x -h n0.170 -s 32 -N 0x1000001B213C9DDA</pre>  <pre>sending echo to 0xBF0027
echo    1 accepted                        6.937 ms
response length 32
     0 02000000 00000001 00010203 04050607
    10 08090a0b 0c0d0e0f 10111213 14151617</pre>  <pre>echo    2 accepted                        6.923 ms
response length 32
     0 02000000 00000002 00010203 04050607
    10 08090a0b 0c0d0e0f 10111213 14151617</pre>  <pre>echo    3 accepted                       84.929 ms
response length 32
     0 02000000 00000003 00010203 04050607
    10 08090a0b 0c0d0e0f 10111213 14151617</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-fcoeadm/">fcoeadm</a></b>(8)</p> <h2>SUPPORT</h2>
<p><b>fcping</b> is part of the <i>fcoe-utils</i> package, maintained through the <i>Open-FCoE</i> project. Resources for both developers and users can be found at the <i>Open-FCoE</i> website http://open-fcoe.org/.</p>
