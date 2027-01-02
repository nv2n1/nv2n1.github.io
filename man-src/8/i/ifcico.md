---
title: "ifcico(8)"
name: "ifcico"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ifcico/"
description: "ifcico – Establish connections with other FTN nodes."
---

<p><b>ifcico</b> - Establish connections with other FTN nodes.</p> <h2>SYNOPSIS</h2>
<p>ifcico [-h] [-x&lt;verbosity&gt;] [-I&lt;file&gt;] [-r0|1] [-n&lt;phone&gt;] [-l&lt;ttydevice&gt;] node</p><p>ifcico [-h] [-x&lt;verbosity&gt;] [-I&lt;file&gt;] [-r0|1] [-t0|1] -a&lt;inetaddr&gt;[:&lt;port&gt;] node</p><p>ifcico tsync | yoohoo | **EMSI_INQC816</p><pre><code>(this implies slave mode)</code></pre><h2>DESCRIPTION</h2>
<p><b>Ifcico</b> stands for &quot;Internet - Fidonet Copy In / Copy Out&quot;, this is a FidoNet(r) compatible transport agent. Currently it supports FTS-0001, YooHoo/2U2 and EMSI handshake protocols, Xmodem (untested), Telink (untested), Modem7 (untested), SEAlink w/overdrive and crash recovery, Bark file and update requests, WaZOO protocols: DietIFNA, plain Zmodem (aka ZedZip, EMSI flag &quot;ZMO&quot;), ZedZap and Hydra, WaZOO file and update requests (nodelist flag should be XA). Password protected requests are not implemented. There are plans to implement Janus protocol in the future.</p>
<p>There is also a special protocol optimized to use over TCP/IP connection, contributed by Stanislav Voronyi &lt;stas@uanet.kharkov.ua&gt;, it is identified by EMSI proto code TCP (not registered).</p>
<p>Outbound directory structure is BinkleyTerm compatible, with domains and point subdirectories (full 5d). There are separate &quot;listed&quot; and &quot;protected&quot; inbound directories for the incoming sessions with the nodes present in the nodelist(s) and with nodes that have a password assigned respectively. Files received during an outbound session are always put into the &quot;protected&quot; directory. (Only &quot;protected&quot; directory is looked up by ifunpack by default).</p>
<p>&quot;Magic&quot; file request processors are executable files placed in the &quot;magic&quot; directory. If request is made for a file with matching name, the executable from the &quot;magic&quot; directory is run, and its stdout sent to the requester. Full requester's address, in the form &quot;John Smith of 1:234/56.7&quot; is passed to the executable in the command line. See &quot;misc/FILES&quot; for an example of a magic request processor. Non- executable files in the &quot;magic&quot; directory are &quot;references&quot;. If a request is made for a file with matching name, the file is read line by line, and request re-made for the name found in each line. Up to 5 levels of recursion are allowed.</p>
<p>To run <i>ifcico</i> in master mode, you must make dialout devices read/writable for <i>ifcico,</i> -B and do the same for the directory where your uucp locks are created (usually /var/lock/).</p>
<p>To make <i>ifcico</i> work in answer mode, you need an FTN-able getty. Linux &quot;standard&quot; <i>getty_ps</i>, and Gert Doering's <i>mgetty</i> (from the <i>mgetty+sendfax</i> package) and later versions have fidonet support built-in. Getty must distinguish incoming FidoNet type calls, and start <i>ifcico</i> with one parameter:</p>

<table> <tr> <td>FTS-0001 call:</td> <td>&quot;ifcico tsync&quot;</td> </tr> <tr> <td>FTS-0006 call:</td> <td>&quot;ifcico yoohoo&quot;</td> </tr> <tr> <td>EMSI call:</td> <td>&quot;ifcico **EMSI_.....&quot;</td> </tr>
</table>
<p>(in the latter case the received EMSI packet should be passed without trailing CR).</p>
<p>If you are using <i>getty_ps,</i> don't forget to create the file /etc/default/uugetty with the contents similar to the following (case sensitive):</p>
<p>FIDO=/usr/local/lib/fnet/ifcico <br/> EMSI=yes</p>
<p>When called without parameters, <i>ifcico</i> runs in slave mode and determines the type of inbound session itself. This mode may be used when <i>ifcico</i> runs as an internet or ISDN daemon.</p>
<p>To make <i>ifcico</i> scan for pending outbound mail and do appropriate calls, start it with &quot;-r1&quot; flag. To force polling of particular nodes, specify these nodes in the command line (addresses should be in domain notation, e.g. &quot;ifcico f23.n5020 f155.n5020&quot;). The latter implies master mode (-r1). Note that &quot;hold&quot; packets and files, as well as file requests, do not cause the node to be polled.</p>
<p>Inbound directory is created automatically if it does not exist, along with the &quot;tmp&quot; subdir. The latter is used while receiving files. After being successfully received, the files are moved up to the &quot;inbound&quot; directory. &quot;protinbound&quot; and &quot;listinbound&quot; directories accept files received during password protected sessions and session with the nodes present in the nodelist(s) respectively.</p>
<p><i>Ifcico</i> can use text format nodelists in original (MS/DOS) form with &lt;CR&gt;&lt;LF&gt;'s as well as in UNIX form, with &lt;LF&gt;'s only. When you get a fresh nodelist, or change the &quot;nodelist&quot; statements in the config file, you must rebuild index with <i>ifindex</i> program.</p>
<p>For outgoing calls, status files are created for nodes, with the extention &quot;.sts&quot;. These are ascii files containg three decimal numbers in a single line:</p>
<p><b>time retries code</b></p>
<p><b>time</b> is the last call attempt time (attempts failing with &quot;retry time not reached&quot; do not count). It is unsigned long representing the number of seconds since the epoch. <br/> <b>retries</b> is the number of consequitve call attempts made that returned &quot;call failed&quot; or &quot;could not establish session&quot;. This field is zeroed when call succeeds. <br/> <b>code</b> is the return code of the last attempt.</p>
<p><i>nlpatch</i> program compiles a new version of the nodelist from the old nodelist and nodediff.</p> <h2>OPTIONS</h2>
<p><b>-h</b> 	Display a short help message.</p>
<p><b>-x Verbosity</b> 	Set the debug verbosity <b>Verbosity</b> may be a number from 0 to 32 to set 'on' bits from 1 to number, or a string of letters where 'a' = bit 1, 'b' = bit 2, etc. up to bit 26.</p>
<p><b>-I File</b> 	Use the alternate configuration file <b>File.</b></p>
<p><b>-r Role</b> 	1 - master, 0 - slave. default is 0 (slave mode) if no <b>node</b> is provided; else the default is 1 (master mode).</p>
<p><b>-a Inetaddr</b> 	Tell an internet address <b>Inetaddr</b> to make a connection by TCP/IP. A specific port can be given ( <b>-a Inetaddr:Port</b> ). The default is the one given by <b>fido</b> in <b>/etc/services.</b></p>
<p><b>-t Mode</b> 	0 - TCP, 1 - Telnet-Vmodem. Tells the mode to use for TCP/IP connections, the default is TCP mode (-t0)</p>
<p><b>-n Phone</b> <br/> For modem conections, this overrides the phone number given in the nodelist</p>
<p><b>-l TtyDevice</b> <br/> For modem connections, this overrides the tty value give in the config file</p>
<p><b>Node</b> 	This is the FTN addres of the node to call. The addres must be in the format &quot;[pNN.]fNN.nNN[.zNN[.domain]]&quot;.</p>
<p><b>tsync</b> | <b>yoohoo</b> | <b>**EMSI_INQC816</b> 	Those values are typically given by an FTN-able getty ( <b>mgetty</b> or <b>getty_ps</b> ), they determine the type of FTN protocol to use. They imply slave mode.</p> <h2>RETURN CODES</h2>
<p><i>ifcico</i> returns maximum return code for all calls made. Codes are as follows:</p>

<table> <tr> <td>0</td> <td>Successfull call</td> </tr> <tr> <td>1</td> <td>Dialout port unavailable</td> </tr> <tr> <td>2</td> <td>Dial failed (no &quot;CONNECT&quot; or TCP connection failed)</td> </tr> <tr> <td>3</td> <td>Could not reset the modem (no &quot;OK&quot;)</td> </tr> <tr> <td>4</td> <td>System locked</td> </tr> <tr> <td>5</td> <td>Retry time not reached</td> </tr> <tr> <td>6</td> <td>Fatal error in nodelist lookup</td> </tr> <tr> <td>7</td> <td>Call prohibited by config options</td> </tr> <tr> <td>8</td> <td>Phone number unavailable</td> </tr> <tr> <td>9</td> <td>No matching ports defined</td> </tr> <tr> <td>10</td> <td>Unused</td> </tr> <tr> <td>&gt;10</td> <td>Session failures (not defined yet)</td> </tr> <tr> <td>30</td> <td>Could not establish session</td> </tr>
</table> <h2>FILES</h2>
<dl> 
<dt><b>$IFLIBDIR/config</b></dt> 
<dd>	Runtime configuration file.</dd> 
<dt><b>/etc/services</b></dt> 
<dd>	Determines the default port number for <b>fido,</b> the port used by ifcico for tcp connections.</dd> 
<dt><b>nodelist.???</b></dt> 
<dd>	A list of nodes in an FTN network. <i>ifcico</i> uses it by compiling it with <b>ifindex</b></dd> 
<dt><b>$BINDIR/ifindex</b></dt> 
<dd>	compiles a nodelist so <i>ifcico</i> can use it.</dd> 
<dt><b>$BINDIR/ifstat</b></dt> 
<dd>	show statistics of calls, etc.  </dd>
</dl> <h2>SEE ALSO</h2>
<p>ifmail(8), ifindex(8), ifinfo(8), <a href="/docs/linux/man/8-ifstat/">ifstat</a>(8), ifpack(8), ifunpack(8), iftoss(8), <a href="/docs/linux/man/8-mgetty/">mgetty</a>(8), getty(1)</p> <h2>ACKNOWLEDGEMENTS</h2>
<p>Some ideas taken from Fidogate/RFmail package, written by Teemu Torma and hacked by Martin Junius. <br/> Some tcp code taken from JE version, written by Tsuneo Tanaka &lt;ttan@twics.com&gt;</p>
<p>Hydra protocol support by Christof Meerwald &lt;cmeerw@htl.fh-sbg.ac.at&gt;</p>
<p>1993, 1994 Eugene Crosser</p>
<p>This is free software. You can do what you wish with it as long as this copyright notice is preserved.</p>
<p>Manpage by Pablo Saratxaga &lt;srtxg@chanae.alphanet.ch&gt;</p>
