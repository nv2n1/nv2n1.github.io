---
title: "protocols(5)"
name: "protocols"
section: "5"
letter: "p"
url: "/docs/linux/man/5-protocols/"
description: "protocols – protocols definition file"
---

<p>protocols – protocols definition file</p> <h2>DESCRIPTION</h2>
<p>This file is a plain ASCII file, describing the various DARPA internet protocols that are available from the TCP/IP subsystem. It should be consulted instead of using the numbers in the ARPA include files, or, even worse, just guessing them. These numbers will occur in the protocol field of any IP header.</p>
<p>Keep this file untouched since changes would result in incorrect IP packages. Protocol numbers and names are specified by the IANA (Internet Assigned Numbers Authority).</p>
<p>Each line is of the following format:</p>

<p><i>protocol number aliases ...</i></p>
<p>where the fields are delimited by spaces or tabs. Empty lines are ignored. If a line contains a hash mark (#), the hash mark and the part of the line following it are ignored.</p>
<p>The field descriptions are:</p>
<dl> 
<dt><i>protocol</i></dt> 
<dd>the native name for the protocol. For example <i>ip</i>, <i>tcp</i>, or <i>udp</i>.</dd> 
<dt><i>number</i></dt> 
<dd>the official number for this protocol as it will appear within the IP header.</dd> 
<dt><i>aliases</i></dt> 
<dd>optional aliases for the protocol.</dd>
</dl>
<p>This file might be distributed over a network using a network-wide naming service like Yellow Pages/NIS or BIND/Hesiod.</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/protocols</i></dt> 
<dd>The protocols definition file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-getprotoent/">getprotoent</a></b>(3)</p>
<p><a href="http://www.iana.org/assignments/protocol-numbers">http://www.iana.org/assignments/protocol-numbers</a></p>
