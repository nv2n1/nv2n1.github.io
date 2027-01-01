---
title: "ax25mond.conf(5)"
name: "ax25mond-conf"
section: "5"
letter: "a"
url: "/docs/linux/man/5-ax25mond-conf/"
description: "ax25mond.conf – Specify the sockets which ax25mond will provide."
---

<p>ax25mond.conf – Specify the sockets which ax25mond will provide.</p> <h2>DESCRIPTION</h2>
<p>The <b>ax25mond.conf</b> file specifies the internet- and unix-sockets which <a href="/docs/linux/man/8-ax25mond/">ax25mond</a>(8) will provide. Example:</p>
<p># Create an internet socket on port 1234 where all the <br/> # AX.25 traffic will be transmitted <br/> rxtx *:1234 <br/> # Create an unix socket where only the received AX.25 <br/> # traffic will be transmitted <br/> rx unix:/var/spool/ax25/monitor <br/>
</p>
<p>You may specify up to 5 sockets (definable in ax25mond.c) and ax25mond will accept up to 50 connects (also definable in ax25mond.c).</p> <h2>FILES</h2>
<p>/etc/ax25/ax25mond.conf</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-ax25mond/">ax25mond</a></b>(8).</p>
