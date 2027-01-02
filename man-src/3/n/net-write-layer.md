---
title: "Net::Write::Layer(3)"
name: "net-write-layer"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-write-layer/"
description: "Net::Write::Layer – base class and constants"
---

<p>Net::Write::Layer – base class and constants</p> <h2>SYNOPSIS</h2>
<pre><code>   use Net::Write::Layer qw(:constants);</code></pre><h2>DESCRIPTION</h2>
<p>This is the base class for <b>Net::Write::Layer2</b>, <b>Net::Write::Layer3</b> and <b>Net::Write::Layer4</b> modules.</p>
<p>It just provides those layers with inheritable attributes, methods and constants.</p> <h2>ATTRIBUTES</h2>
<dl> 
<dt><b>dev</b></dt> 
<dd>Network interface to use.</dd> 
<dt><b>dst</b></dt> 
<dd>Target IPv4 or IPv6 address.</dd> 
<dt><b>protocol</b></dt> 
<dd>Transport layer protocol to use (TCP, UDP, ...).</dd> 
<dt><b>family</b></dt> 
<dd>Adresse family to use (NW_AF_INET, NW_AF_INET6).</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt><b>new</b></dt> 
<dd>Object constructor. Returns undef on error.</dd> 
<dt><b>open</b></dt> 
<dd>Open the descriptor, when you are ready to <b>send</b>. Returns undef on error.</dd> 
<dt><b>send</b> (scalar)</dt> 
<dd>Send the raw data passed as a parameter. Returns undef on failure, true otherwise.</dd> 
<dt><b>close</b></dt> 
<dd>Close the descriptor.</dd> 
<dt><b>nw_getsaddr</b></dt> 
 
<dt><b>nw_inet_pton</b></dt> 
<dd>Internal functions.</dd>
</dl> <h2>CONSTANTS</h2>
<dl> 
<dt><b>NW_AF_INET</b></dt> 
 
<dt><b>NW_AF_INET6</b></dt> 
 
<dt><b>NW_AF_UNSPEC</b></dt> 
<dd>Address family constants, for use with <b>family</b> attribute.</dd> 
<dt><b>NW_IPPROTO_IP</b></dt> 
 
<dt><b>NW_IPPROTO_IPv6</b></dt> 
 
<dt><b>NW_IPPROTO_ICMPv4</b></dt> 
 
<dt><b>NW_IPPROTO_TCP</b></dt> 
 
<dt><b>NW_IPPROTO_UDP</b></dt> 
 
<dt><b>NW_IPPROTO_ICMPv6</b></dt> 
<dd>Transport layer protocol constants, for use with <b>protocol</b> attribute.</dd> 
<dt><b>NW_IP_HDRINCL</b></dt> 
 
<dt><b>NW_IPPROTO_RAW</b></dt> 
<dd>Mostly used internally.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::Write::Layer2, Net::Write::Layer3, Net::Write::Layer4</p> <h2>AUTHOR</h2>
<p>Patrice &lt;GomoR&gt; Auffret</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 2006-2015, Patrice &lt;GomoR&gt; Auffret</p>
<p>You may distribute this module under the terms of the Artistic license. See LICENSE.Artistic file in the source distribution archive.</p>
