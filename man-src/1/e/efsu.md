---
title: "efsu(1)"
name: "efsu"
section: "1"
letter: "e"
url: "/docs/linux/man/1-efsu/"
description: "efsu – Ethernet Frame Send Utility"
---

<p>efsu – Ethernet Frame Send Utility</p>
 <h2>SYNOPSIS</h2>
<p>efsu [options] file [file] [...]</p><p>efsu [options] [&lt;stdin]</p><h2>DESCRIPTION</h2>
<p>Sends custom Ethernet frames over a specific host Ethernet interface.</p>

<p>A frame is specified as a text stream of hexadecimal octets read from one or more frame description files or from stdin. Each octet is converted to a binary byte, buffered and transmitted over the network on the specified host interface. The program assumes that frames are valid and will transmit whatever you specify, right or wrong. The program only checks minimum and maximum frame length.</p>

<p>Frame descriptions are stored as plain text files. Multiple frames may be specified in one file by separating them with a semicolon. All descriptions in a file are read and sent immediately but multiple files may be specified on the command line and options allow pauses between files, command line repetition and pauses between command line iterations.</p>

<p>A frame descriptions is a continuous stream of hexadecimal digits. Intervening text, punctuation, white space and comments are discarded. Hex characters inside script-style, C-style or C++-style comments are ignored. Script-style comments include all characters between a hash ('<b>#</b>') and the next newline or EOF. C-style and C++-style comments follow normal language rules. Comments may be used to document frame descriptions or hide frame segments. In the end, there must be an even number of hex digits that represent 60 to 1518 octets;</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-<b>d </b><i>address</i></dt> 
<dd>Replace the destination Ethernet address of each transmitted frame with the option argument. The destination address consists of 12 hex digits in upper, lower or mixed case. Octets may be seperated with colons for clarity but colons are not required.  </dd> 
<dt>-<b>e </b><i>ethertype</i></dt> 
<dd>Echo received frames having <i>ethertype</i>. This effectively filters received frames but does not filter transmitted frames. The ethertype is expressed in hexadecimal without the &quot;<b>0x</b>&quot; prefix. The keyword &quot;<b>hp10</b>&quot; can be used for <b>887B</b> and keyword &quot;<b>hpav</b>&quot; can be used for <b>88E1</b>.  </dd> 
<dt>-<b>h</b></dt> 
<dd>Replace the source address of each transmitted frame with the Ethernet address of the host interface used to send the frame. This allows frames to be sent correctly from any host interface. Use option <b>-i</b> to specify an interface.  </dd> 
<dt>-<b>i </b><i>interface</i></dt> 
<dd>The host interface used to send frames. The default is &quot;<b>eth1</b>&quot; because most people use &quot;eth0&quot; as their principle network connection; however, if the string &quot;<b>PLC</b>&quot; is defined in the environment then it will over-ride the program default. Any interface specified on the command line will over-ride the default.  </dd> 
<dt>-<b>l </b><i>count</i></dt> 
<dd>Repeat command line <i>count</i> times by re-sending all files each time. The default is <b>1</b>.  </dd> 
<dt>-<b>p </b><i>seconds</i></dt> 
<dd>Pause between each file on the command line. The default is <b>0</b> seconds.  </dd> 
<dt>-<b>t </b><i>timer</i></dt> 
<dd>Read timeout in milliseconds. Values range from 0 through UINT_MAX. This is the maximum time allowed for a response. The default is 50 milliseconds.  </dd> 
<dt>-<b>v</b></dt> 
<dd>Dumps transmitted frames on stdout as they are sent. If an Ethertype was specified using option <b>-e</b> the received frames having that Ethertype will also be dumped.  </dd> 
<dt>-<b>w </b><i>seconds</i></dt> 
<dd>Wait between command line iterations. The default is <b>0</b> seconds.  </dd>
</dl> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>file</i></dt> 
<dd>The name of a file containing one or more frame specifications. When more than one file is specified, <b>efsu</b> behaves like the <b>cat</b> utility by reading and sending each file in turn. The program makes no assumptions based on filename or extension and enforces no filename conventions; however, giving frame description files the *.hex extension is a good convention. Some toolkit distributions include example <b>.hex</b> files in the source folder. These files are not needed for proper execution and may be deleted.  </dd>
</dl> <h2>NOTES</h2>
<p>One way to create a frame description file is to cut-and-paste output from a packet sniffer program and discard the line numbers and ASCII text columns. You can then break out selected frame segments onto new lines and insert comments.</p>
 <h2>EXAMPLES</h2>
<p>For example, a simple file might look like:</p>

<p> <br/> #!/usr/local/bin/efsu -ieth0 <br/> # file: abc.hex <br/> # ===================================== <br/> # this is an example frame description; <br/> # ------------------------------------- <br/> 00 B0 52 00 00 01 <br/> // 00 B0 52 BE DE 73 <br/> 00 E0 45 DA DA 07 <br/> 88 E1 <br/> /* content */ <br/> 00 00 00 00 00 00 00 00 <br/> 00 00 00 00 00 00 00 00 <br/> 00000000 0000 00 /* control byte */ 00 <br/> 00 00 00 00 00 00 00 00 <br/> 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 <br/> 00 00 00 00 00 00 00 00</p>

<p>The bang path permits direct execution of the file if 1) <b>efsu</b> is installed in the bang path directory, 2) the description file has execute permissions and 3) the user has execute privileges for that file. The script-style, C++-style and C-style comments are ignored along with any white space. Only the hexadecimal octets are read and sent. Since the number of octets exceeds 60 and the number of digits is even, <b>efsu</b> will report no errors and send the packet. There is no guarantee that this packet is valid.</p>

<p>Assuming the above file is named <b>abc.hex</b>, we can transmit the file over the network as an Ethernet frame with the next command. A hexadecimal dump of the transmitted frame appears on the console because option <b>-v</b> is present.</p>

<p> <br/> # efsu abc.hex -v <br/> 00000000 00 B0 52 00 00 01 00 E0 45 DA DA 07 88 E1 00 00 ..R.....E....... <br/> 00000010 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000020 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000030 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000040 00 00 00 00 00 00 ......</p>

<p>Since every host interface has a different hardware address, one can replace the source address of transmitted frames with the actual host interface address using option <b>-h</b>. Observe that the source address above has been replaced with that of the local host interface used to transmit the frame.</p>

<p> <br/> # efsu abc.hex -vh <br/> 00000000 00 B0 52 00 00 01 <b>00 0F EA 10 D5 1C</b> 88 E1 00 00 ..R............. <br/> 00000010 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000020 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000030 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000040 00 00 00 00 00 00 ......</p>

<p>You can also direct the frame to another device using option <b>-d</b>. Observe that the destination address above has been replaced with the one specified on the command line.</p>

<p> <br/> # efsu abc.hex -vhd 00b052beef01 <br/> 00000000 <b>00 B0 52 BE EF 01</b> 00 0F EA 10 D5 1C 88 E1 00 00 ..R............. <br/> 00000010 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000020 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000030 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 ................ <br/> 00000040 00 00 00 00 00 00 ......</p>
 <h2>SEE ALSO</h2>
<p><b>amp</b>(<b>1</b>), <b>hpav</b>(<b>1</b>)</p>
 <h2>CREDITS</h2><p> Charles Maier</p>
