---
title: "cyclades-devices(5)"
name: "cyclades-devices"
section: "5"
letter: "c"
url: "/docs/linux/man/5-cyclades-devices/"
description: "cyclades-devices – tables for driving cyclades-serial-client"
---

<p>cyclades-devices – tables for driving cyclades-serial-client</p>
 <h2>DESCRIPTION</h2>
<p>The cyclades-devices file supplies all mapping between Unix device files (/dev/*) and the addresses of serial ports of Cyclades Terminal Servers. It contains one entry for each serial port, with the following format:</p>
<p>device:rastype:rasname:physport:type:options</p>
<p>Note: A # character at beginning of line indicates a comment</p>
<p>The entry fields are:</p>

<dl> 
<dt><b>devname</b></dt> 
<dd>- A full pathname of the file that will be associated to the serial port. It must start with a &quot;/dev/&quot; preffix. Two naming schemes may be used here: - devname does not exist, and will be linked to a free pseudo-tty. This is the default behavior of cyclades-ser-cli. - devname is the name of a valid slave pseudo-tty. In this case, the ´-t 1´ option must be assigned in options field. (Note: this option is not supported by this release).  </dd> 
<dt><b>rastype</b></dt> 
<dd>- Terminal Server type: - prts, for Cyclades Pr302X/TS Terminal Servers. - path, for Cyclades PathRAS Terminal Server.  </dd> 
<dt><b>rasname</b></dt> 
<dd>- Host Name or IP Address of the Terminal Server where the serial port resides.  </dd> 
<dt><b>physport</b></dt> 
<dd>- Number of physical port in the Terminal Server. If ´physport´ is assigned to zero, ´rasname´ will be treated as the IP address associated with this port, in a IP-based addressing scheme.  </dd> 
<dt><b>type	</b></dt> 
<dd>- Server type that will be contacted to handle the serial port: - rtelnet, for Remote Telnet Server - socket, for Socket Server  </dd> 
<dt><b>options</b></dt> 
<dd>- Per-port specific options, passed to cyclades-ser-cli program.  </dd>
</dl> <h2>EXAMPLES</h2>
<p>1. Device on a PR3020/TS Terminal Server pr3k Port 1, accessed through /dev/ctty01 device file name, using telnet protocol (remote telnet server)</p>
<p>/dev/ctty01:prts:pr3k:1:rtelnet:</p>
<p>2. The same device, but with an IP address pr3k_port1 associated to the serial port (IP-based port addressing)</p>
<p>/dev/ctty01:prts:pr3k_port1:0:rtelnet:</p>
<p>3. Device on a PathRAS Terminal Server pr3k Port 2, accessed through /dev/ctty02 device file name, using socket protocol (socket server)</p>
<p>/dev/ctty02:path:pr3k:2:socket:</p>
 <h2>FILES</h2>
<p>/etc/cyclades-devices	This file</p>
 <h2>SEE ALSO</h2>
<p><b>cyclades-serial-client</b>(1), <b>cyclades-ser-cli</b>(1)</p>
