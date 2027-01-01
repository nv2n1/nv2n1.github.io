---
title: "rxecho.conf(5)"
name: "rxecho-conf"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rxecho-conf/"
description: "rxecho.conf – control rxecho AX.25 packet routing."
---

<p>rxecho.conf – control rxecho AX.25 packet routing.</p> <h2>DESCRIPTION</h2>
<p><b>Rxecho.conf</b> controls the copying of packets between AX.25 ports performed by the program rxecho. The format of the configuration file is:</p>
<p>portin	portout		* | callsign...</p>
<p>Each entry in the file represents a one-way packet flow between ports. Any packet received on portin is copied to portout, if its destination callsign or the next callsign to digipeat the frame is in the list of callsigns. If the callsign list is replaced by a “*” then all packets are copied. The configuration file may contain comments that begin with a #.</p> <h2>FILES</h2>
<p>/etc/ax25/rxecho.conf</p> <h2>SEE ALSO</h2>
<p><b>axports</b>(8), <b><a href="/docs/linux/man/8-rxecho/">rxecho</a></b>(8).</p>
