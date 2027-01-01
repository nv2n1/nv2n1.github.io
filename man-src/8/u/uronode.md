---
title: "uronode(8)"
name: "uronode"
section: "8"
letter: "u"
url: "/docs/linux/man/8-uronode/"
description: "URONode – Node front end for AX.25, NET/ROM, Rose and TCP"
---

<p>URONode – Node front end for AX.25, NET/ROM, Rose and TCP</p> <h2>SYNOPSIS</h2>
<pre><code>node</code></pre><h2>DESCRIPTION</h2>
<p><b>URONode</b> is a simple node front end, modelled after the node shells of LinuxNode, AWZNode, and Flexnode.</p> <h2>COMMANDS</h2>
<p>The following commands are supported for users of <b>URONode:</b></p>
<dl> 
<dt><b>?</b></dt> 
<dd>Give short list of available commands.</dd> 
<dt><b>Announce</b></dt> 
<dd>Reads the file uronode.announce. This is like a local announcement wall where you can give your locals connecting into your node a chance to see the local activities going on like a cork board with posted announcements.</dd> 
<dt><b>Bye</b></dt> 
<dd>Disconnect user from the node.</dd> 
<dt><b>Connect &lt;call | alias&gt; [s|d] For NETROM</b></dt> 
 
<dt><b>Connect &lt;port&gt; &lt;call&gt; [via &lt;call1&gt; ...] [d|s] For AX.25</b></dt> 
 
<dt><b>Connect &lt;call&gt; &lt;address&gt; [&lt;digi&gt;] [d|s] For ROSE</b></dt> 
 
<dt><b>Connect &lt;destination&gt; [s|d] For FlexNet</b></dt> 
<dd> <p>Initiates an AX25, NET/ROM, ROSE or Flexnet connection to a remote host. If more than two parameters are entered and the second parameter is ten charachers in length then it is interpreted as a ROSE connection, otherwise the first parameter is interpreted as a port name and AX25 is used to make the connection via that port. If only one parameter is given the connection is made searching for the callsign in NET/ROM nodes, in AX25 Fixed links, in FlexNet destinations and last in Mheard database in this order.	</p> <p>For a ROSE connection the &lt;address&gt; part must be exactly six or ten digits. If only six digits are supplied, the DNIC (first four digits) default to the local DNIC. The local DNIC is assumed to be that of the first configured Rose port in /etc/ax25/rsports.</p> <p>The user may optionally supply as the last argument a single character which modifies the default behaviour on disconnection of the connection. If a single `s' is entered as the last argument, then when the remote host disconnects you will be returned to this node. If a single `d' is entered as the last argument, you will be disconnected from this node too. The Default behaviour (neither `s' nor `d' entered) is configured in the node configuration file and depends on the sysop preference.</p> </dd> 
<dt><b>CAllbook &lt;call&gt;[@&lt;server&gt;]</b></dt> 
<dd>Retrieve data about a callsign from an internet-accessible callbook server. The server name can usually be omitted, since the default server configured by the operator is usually valid. The default setting can be overridden by specifying a host name.</dd> 
<dt><b>Escape [&lt;escape string&gt;]</b></dt> 
<dd>Override the sysop configured default escape character setting. If the Escape command is given without an argument then the current escape character setting is returned to the user. The escape string may be specified using any of the well known codings:</dd>
<dd><b>&lt;char&gt;</b> to enter the escape character in its binary form.</dd> 
 
<dd><b>^C</b> to enter the escape character as a control character value.</dd> 
 
<dd><b>NNN</b> to set the escape character to a Decimal value.</dd> 
 
<dd><b>0xNN</b> to set the escape character to a HexaDecimal value.</dd> 
 
<dd><b>0NNN</b> to set the escape character to an Octal value.</dd> 
 
<dd><b>off</b> to disable the escape character.</dd></dl>
<dl> 
<dt><b>Finger [&lt;username&gt;][@&lt;hostname&gt;]</b></dt> 
<dd>Retrieve information about users of a system. If the user name is omitted, shows the users currently logged on the host. If the hostname is omitted, defaults to the local host.</dd> 
<dt><b>Help [&lt;command&gt;]</b></dt> 
<dd>Give help for the specified command or this text if no command is specified. Commands can not be abbreviated. Use the &quot;?&quot; command to retrieve a list of available commands.</dd> 
<dt><b>HOst &lt;hostname&gt; | &lt;ip address&gt;</b></dt> 
<dd>Give the Domain Name Service host name information about &lt;hostname&gt; or &lt;ip address&gt;.</dd> 
<dt><b>Info</b></dt> 
<dd>Display the version information and the contents of the /usr/local/etc/ax25/uronode.info file, which should describe any aspects of your system that you would like to brag about.</dd> 
<dt><b>INTerfaces</b></dt> 
<dd>Display the node's interface schema, most folks often call these &quot;ports&quot;.</dd> 
<dt><b>Jheard</b><i>&lt;interface&gt;</i></dt> 
<dd>Displays the last 20 stations heard to this node. You may use an interface name to get the last 20 stations heard to that particular interface.</dd> 
<dt><b>JLong</b><i>&lt;interface&gt;</i></dt> 
<dd>Displays the full list of the heards database up to the last 100 callsigns. Add the name of an interface for the full heards listing for that specific interface.</dd> 
<dt><b>Links [d | n | v | &lt;call&gt;]</b></dt> 
<dd>Shows the AX25 link table of the local node. The destinations on this list can be reached using the Connect command without knowing the actual network path used (assuming the network is OK). <p>The optional parameter d show the AX25 nodes directly linked. The optional parameter n show the AX25 nodes linked connecting another node and passing a string like &quot;C XX0XX&quot;. The optional parameter v show the AX25 links via digipeaters.</p> <p>You can also specify a destination callsign to get the verbose information for a single destination.</p> </dd> 
<dt><b>Nodes [* | &lt;node&gt;]</b></dt> 
<dd>Show the NET/ROM node table of the local host. The nodes on this list can be reached using the Connect command without knowing the actual network path used (assuming the network is OK). <p>The optional argument '*' toggles verbose mode, showing the Obsolescence counter, relative path quality and the port and neighbour node used to reach each node. You can also specify a node callsign to get the verbose information for a single node. In that case a &quot;which&quot; field that tells what route the kernel will use to reach the node is also shown.</p> </dd> 
<dt><b>Ping &lt;host&gt; [&lt;size&gt;]</b></dt> 
<dd>Check if a host can be reached trough the network by sending an ICMP Echo Request packet to the host and waiting for it to reply. If a reply is received the round-trip-time (RTT) between the local and remote hosts is shown. <p>If an optional length is specified the data portion of the packet is filled with length number of bytes up to 128.</p> </dd> 
<dt><b>Routes</b></dt> 
<dd>Shows the NET/ROM route table of the local host (eg. the nodes which the local node directly talks with). These nodes are used to reach the other nodes on the node table. Fields shown are:</dd>
<dd><b>Link</b> Is there an AX25 connection active to this node.</dd> 
 
<dd><b>Port</b> Which port is this route on.</dd> 
 
<dd><b>Callsign</b> The callsign of the neighbour node.</dd> 
 
<dd><b>Quality</b> A relative quality for the path (0-255).</dd> 
 
<dd><b>Destinations</b> Number of other nodes reached via this route.</dd> 
 
<dd><b>Lock</b> Is the quality of this route locked by the operator.</dd> 
 
<dd><b>QSO</b> Number of NET/ROM session enties.</dd></dl>
<dl> 
<dt><b>Telnet &lt;host&gt; [&lt;port&gt;] [&lt;string&gt;] [d|s]</b></dt> 
<dd>Initiate a telnet session to a remote host using TCP/IP. By default, the telnet command connects to the TCP port 23 (allocated for telnet). You can specify another TCP port or a TCP port name. <p>If an optional third argument &lt;string&gt; is given, that string, followed by a CRLF is sent to the remote host right after the connection is established. This is mainly useful for command aliases.</p> <p>If a single `s' is entered as the last parameter, then when the remote host disconnects you will be returned to this node. If a single `d' is entered as the last parameter, you will be disconnected from this node too. Default behaviour (neither `s' nor `d' entered) depends on sysop configuration.</p> </dd> 
<dt><b>MSG &lt;user&gt; &lt;message&gt;</b></dt> 
<dd>Send a message to another user of the node. The user in question must be in idle state (ie. not connected/connecting anywhere or running a program). <p>If the user has an SSID other than zero, the SSID must be specified. If multiple users are logged in with the same callsign/SSID pair, those who are in idle state, get the message.</p> </dd> 
<dt><b>Users</b></dt> 
<dd>Show a list of users currently connected to the local node, where the users are coming from, and what are they doing at the moment.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/usr/local/etc/ax25/uronode.conf</b></dt> 
<dd>URONode configuration file.</dd> 
<dt><b>/usr/local/etc/ax25/uronode.perms</b></dt> 
<dd>URONode permissions file.</dd> 
<dt><b>/usr/local/etc/ax25/uronode.users</b></dt> 
<dd>URONode users settings file.</dd> 
<dt><b>/usr/local/etc/ax25/uronode.motd</b></dt> 
<dd>URONode message of the day file.</dd> 
<dt><b>/usr/local/etc/ax25/uronode.info</b></dt> 
<dd>The response to the 'info' command. This file should be edited to reflect the local configuration.</dd> 
<dt><b>/usr/local/var/ax25/node/loggedin</b></dt> 
<dd>Database of current users.</dd> 
<dt><b>/usr/local/var/ax25/mheard/mheard.dat</b></dt> 
<dd>Information about AX.25 stations heard.</dd> 
<dt><b>/usr/local/var/ax25/node/help/*.hlp</b></dt> 
<dd>The online help files.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>uronode.conf</b>(5), <b>uronode.perms</b>(5), <b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b><a href="/docs/linux/man/8-ax25d/">ax25d</a></b>(8), <b><a href="/docs/linux/man/8-mheardd/">mheardd</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Brian Rogers N1URO &lt;n1uro@n1uro.com&gt;</p> <h2>THANKS TO</h2>
<p>Stefano Noferi IZ5AWZ &lt;iz5awz@radio-gw.cnuce.cnr.it&gt; <br/> Tomi Manninen OH2BNS &lt;tpmannin@cc.hut.fi&gt; <br/> Alan Cox GW4PTS &lt;gw4pts@gw4pts.ampr.org&gt; <br/> Roy PE1RJA &lt;roy@esrac.ele.tue.nl&gt;</p>
