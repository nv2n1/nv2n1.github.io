---
title: "netromd(8)"
name: "netromd"
section: "8"
letter: "n"
url: "/docs/linux/man/8-netromd/"
description: "netromd – Send and receive NET/ROM routing messages"
---

<p>netromd – Send and receive NET/ROM routing messages</p> <h2>SYNOPSIS</h2>
<pre><code>netromd [-c] [-d] [-i] [-l] [-p pause] [-q quality] [-t interval] [-v]</code></pre><h2>DESCRIPTION</h2>
<p>For a NET/ROM based network to operate correctly, a periodic broadcast of routing information needs to occur. Typically this occurs once every hour on every port which is expected to carry NET/ROM traffic. The purpose of <b>netromd</b> is to send and receive NET/ROM routing broadcasts. To operate correctly a set of parameters that corresponds to each AX.25 port needs to be passed to the program. This information is encoded in a configuration file, by default which is /etc/ax25/nrbroadcast with each line representing one port, see the manual page for <b><a href="/docs/linux/man/5-nrbroadcast/">nrbroadcast</a></b>(5).</p>
<p>To cut down the length of these routing broadcasts, only the information about the highest quality neighbour for a particular node is transmitted. The transmission is also limited to those node that have a certain minimum value in their obsolesence count, this value is decremented every time a routing broadcast is transmitted, and is refreshed by receiving a routing broadcast which contains that particular node.</p>
<p>The value of the default quality is traditionally assigned a value that represents the quality of the radio links on that port. A higher number representing better radio links with 255 (the maximum) reserved for wire connections. The practise in the UK is to set the default quality to a low value, typically 10, and manually set up the trusted neighbouring nodes in the neighbour list manually. The worst quality for auto-updates value is a way to filter out low quality (ie distant) nodes.</p>
<p>The verbose flag may be either 0 or 1, representing no and yes. By specifying no, the program will only generate a routing message containing information about the node on which it is running, by specifying the yes option, all the information in the nodes routing tables will be transmitted. The quality advertised for the other node callsigns on this machine may be set using the -q option.</p>
<p>Between each transmission <b>netromd</b> pauses for five seconds (default) in order to avoid flooding the channels that it must broadcast on. The value of this delay is settable with the -p option.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>Forces strict compliance to Software 2000 specifications. At present this only determines how node mnemonics with lower case characters will be handled. With compliance enabled mixed case node mnemonics will be ignored. The default is to accept node mnemonics of mixed case.</dd> 
<dt><b>-d</b></dt> 
<dd>Switches on debugging messages, the default is off. Logging must be enabled for them to be output.</dd> 
<dt><b>-i</b></dt> 
<dd>Transmit a routing broadcast immediately, the default is to wait for the time interval to elapse before transmitting the first routing broadcast.</dd> 
<dt><b>-l</b></dt> 
<dd>Enables logging of errors and debug messages to the system log. The default is off.</dd> 
<dt><b>-p pause</b></dt> 
<dd>Sets the delay between transmissions of individual routing broadcast packets. The default is five seconds.</dd> 
<dt><b>-q quality</b></dt> 
<dd>Sets the quality of the subsidiary nodes relative to the main node. The default is 255.</dd> 
<dt><b>-t interval</b></dt> 
<dd>The time interval between routing broadcasts, in minutes. The default is 60 minutes.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<pre>/proc/net/nr_neigh
/proc/net/nr_nodes
/etc/ax25/axports
/etc/ax25/nrbroadcast</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/5-nrbroadcast/">nrbroadcast</a></b>(5), <b><a href="/docs/linux/man/4-netrom/">netrom</a></b>(4), <b><a href="/docs/linux/man/8-nrparms/">nrparms</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
