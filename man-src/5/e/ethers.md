---
title: "ethers(5)"
name: "ethers"
section: "5"
letter: "e"
url: "/docs/linux/man/5-ethers/"
description: "ethers – Ethernet address to IP number database"
---

<p>ethers – Ethernet address to IP number database</p> <h2>DESCRIPTION</h2>
<p><b>/etc/ethers</b> contains 48 bit Ethernet addresses and their corresponding IP numbers, one line for each IP number:</p>

<p><i>Ethernet-address</i> <i>IP-number</i></p>
<p>The two items are separated by any number of SPACE and/or TAB characters. A <b>#</b> at the beginning of a line starts a comment which extends to the end of the line. The <i>Ethernet-address</i> is written as <i>x</i>:<i>x</i>:<i>x</i>:<i>x</i>:<i>x</i>:<i>x</i>, where <i>x</i> is a hexadecimal number between <b>0</b> and <b>ff</b> which represents one byte of the address, which is in network byte order (big-endian). The <i>IP-number</i> may be a hostname which can be resolved by DNS or a dot separated number.</p> <h2>EXAMPLES</h2>
<p>08:00:20:00:61:CA pal</p> <h2>FILES</h2>
<p>/etc/ethers</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-arp/">arp</a></b>(8), <b><a href="/docs/linux/man/8-rarp/">rarp</a></b>(8)</p>
