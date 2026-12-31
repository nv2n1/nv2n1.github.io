---
title: "rsparms(8)"
name: "rsparms"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rsparms/"
description: "rsparms – Configure the Rose interface."
---

<p>rsparms – Configure the Rose interface.</p> <h2>SYNOPSIS</h2>
<p>rsparms -nodes add|del address[/mask] port neigh [digis...]</p><p>rsparms -nodes list</p><p>rsparms -call &lt;callsign&gt;|none</p><p>rsparms -version</p><h2>DESCRIPTION</h2>
<p>This program is used to manipulate the routing tables of the Rose network layer. To set up a new route to a Rose node in the routing tables you must use the nodes option. All of the parameters are needed to add the node. It is probably best to illustrate with an example:</p>
<p><b>	rsparms -nodes add 2080192303 144 F1OAT-11</b></p>
<p>This creates a new route to a distant node with the address 2080192303 and the packets for that node should be sent on AX.25 port 144 to my immediate neighbour F1OAT-11 without going through any digipeaters. For example to set up the same node but via a digipeater I would use:</p>
<p><b>	rsparms -nodes add 2080192303 144 F1OAT-11 F6PRA-9</b></p>
<p>It is also possible to remove a route to a distant node with the same command except that the “add” is replaced by a “del”. The other parameters must also be present. If the node has no other routes then the node will be deleted, and the neighbour node that the connections go via may also be deleted if no other node route uses it.</p>
<p>You may list the configured Rose routes using the following syntax:</p>
<p><b>	rsparms -nodes list</b></p>
<p>This program may also be used to set up a common AX.25 level 2 callsign that will be used for the ROSE node. By default no special level 2 callsign is set, but setting it will replace any existing level 2 callsign and register another one. Setting the callsign to “none” will remove the level 2 callsign. For example:</p>
<p><b>	rsparms -call VK2KTJ-10</b></p>
<p>would set the callsign used by Rose internode traffic to VK2KTJ-10.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-version</b></dt> 
<dd>Display the version information.</dd>
</dl> <h2>FILES</h2>
<p>/etc/ax25/axports <br/> /etc/ax25/rsports</p> <h2>SEE ALSO</h2>
<p><b>call</b>(1), <b><a href="/docs/linux/man/4-rose/">rose</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/5-rsports/">rsports</a></b>(5), <b><a href="/docs/linux/man/8-rsparms/">rsparms</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
