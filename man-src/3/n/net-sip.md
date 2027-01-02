---
title: "Net::SIP(3)"
name: "net-sip"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-sip/"
description: "Net::SIP – Framework SIP (Voice Over IP, RFC3261)"
---

<p>Net::SIP – Framework SIP (Voice Over IP, RFC3261)</p> <h2>SYNOPSIS</h2>
<pre><code>...</code></pre><h2>DESCRIPTION</h2>
<p>Net::SIP consists of packages for handling the SIP packets, for transport of the packets, for processing the packets and on top of all that a simplified layer for common tasks.</p>
<p>Addionally Net::SIP::Util provides utility functions and Net::SIP::Debug provides a debugging layer used by all these packages. Especially it provides the function <b>invoke_callback</b> which is used for all callbacks unless documentation specifies otherwise. This function supports a variety of different callback styles.</p>
<p>For first and simple applications you best start with Net::SIP::Simple. If this is no longer enough you might look at the details of Net::SIP::Dispatcher, Net::SIP::Endpoint, Net::SIP::Register and Net::SIP::StatelessProxy. Although these packages are in itself well documented the functionality and the design is best understandable if you look how it gets used in the source of Net::SIP::Simple.</p> <h3>SIP packet handling</h3>
<dl> 
<dt>Net::SIP::Packet</dt> 
<dd>The base class for handling SIP packets and provides ways to parse, construct and manipulate SIP packets.</dd> 
<dt>Net::SIP::Request</dt> 
<dd>Derived from Net::SIP::Packet and handles the request packets. Provides ways to create special requests like ACK or CANCEL based on previous requests and responses, for creating responses based on requests, for authorization of requests.</dd> 
<dt>Net::SIP::Response</dt> 
<dd>Derived from Net::SIP::Packet and handles the response packets.</dd> 
<dt>Net::SIP::SDP</dt> 
<dd>Handles SDP bodies from SIP packets. Provides ways to parse, construct these bodies, to get media information from them and to manipulate the SDP data for NAT etc.</dd>
</dl> <h3>Transport of SIP packets</h3>
<dl> 
<dt>Net::SIP::Leg</dt> 
<dd>Encapsulates socket for transport of packet. Provides way to find out, if target is reachable through this socket. Prepares incoming, outgoing and forwarding packets by removing or adding header like <b>Via</b>, <b>Record-Route</b>.</dd> 
<dt>Net::SIP::Dispatcher</dt> 
<dd>Handles new packets coming in through a Net::SIP::Leg. Delivers outgoing packets through the appropriate Net::SIP::Leg. Handles timeouts and retransmission of outgoing packets, lookup of the appropriate leg through DNS etc.</dd> 
<dt>Net::SIP::Dispatcher::Eventloop</dt> 
<dd>Simple implementation of an event loop for handling socket events and timers. Can be replaced to integrate into other event loops, like Tk, Lib::Event or POE.</dd>
</dl> <h3>Processing of SIP packets, application layer</h3>
<dl> 
<dt>Net::SIP::Endpoint</dt> 
<dd>Implements a SIP endpoint (UAC,UAS). Provides ways to INVITE or BYE calls or to handle incoming calls. Calls themselves will be handled by Net::SIP::Endpoint::Context.</dd> 
<dt>Net::SIP::Registrar</dt> 
<dd>Simple implementation of a registrar.</dd> 
<dt>Net::SIP::StatelessProxy</dt> 
<dd>Simple implementation of a stateless proxy. Stateful proxies should probably be implemented by putting multiple Net::SIP::Endpoints together.</dd> 
<dt>Net::SIP::Blocker</dt> 
<dd>Can block requests by method name with custom error code.</dd> 
<dt>Net::SIP::ReceiveChain</dt> 
<dd>Can contain various objects for processing objects. Useful in connection with Net::SIP::Authorize.</dd> 
<dt>Net::SIP::Redirect</dt> 
<dd>Works together with a registrar and redirects requests.</dd> 
<dt>Net::SIP::Authorize</dt> 
<dd>If put into a Net::SIP::ReceiveChain it requests and checks authorization and gives only authorized requests to the next member of the chain.</dd>
</dl> <h3>Simplified Layer for common tasks</h3>
<dl> 
<dt>Net::SIP::Simple</dt> 
<dd>Provides simple layer for common tasks and tests, like sending a voice message to somebody, receiving a message or even implementing an answer machine. Together with Net::SIP::Simple::RTP it is possible to handle simple RTP data (PCMU/8000).</dd>
</dl> <h3>Error handling</h3>
<p>Unless otherwise documented the common way to propagate errors is to raise an exception, e.g. call <b>die()</b>. This might especially happen when parsing packets from strings, so unless you want to crash your application on bad input you should catch these exceptions with eval.</p> <h2>EXPORTS</h2>
<p>By default nothing is exported. There are various arguments for exporting:</p>
<dl> 
<dt>:alias</dt> 
<dd>Exports constants as aliases for the Net::SIP::* packages, e.g. 'Simple' for 'Net::SIP::Simple', 'Registrar' for 'Net::SIP::Registrar', 'Packet' for 'Net::SIP::Packet', 'NATHelper_Client' for 'Net::SIP::NATHelper::Client' <br/> etc.</dd> 
<dt>:util</dt> 
<dd>Exports everything (tag ':all') from Net::SIP::Util.</dd> 
<dt>:debug</dt> 
<dd>Exports the default exports from Net::SIP::Debug.</dd> 
<dt>:all</dt> 
<dd>Everything from ':debug', ':util' and ':alias'.</dd> 
<dt>rtp=MINPORT-MAXPORT|rtp:MINPORT-MAXPORT</dt> 
<dd>Set the range of ports to be used for creating RTP sockets to MINPORT..MAXPORT. This affects Net::SIP::Util::create_rtp_sockets.</dd> 
<dt>debug=LEVEL|debug:LEVEL</dt> 
<dd>Set Debugging level to LEVEL</dd> 
<dt>string</dt> 
<dd>Strings where the first character is upper case will be interpreted as aliases for Net::SIP::* and it will try to export it. If the first character is lower case it will try to import it from Net::SIP::Util.</dd>
</dl> <h3>EXAMPLES</h3>
<pre>  use Net::SIP 'invoke_callback'; # use Net::SIP::Util 'invoke_callback'
  use Net::SIP ':debug';          # use Net::SIP::Debug
  use Net::SIP ':util';           # use Net::SIP::Util ':all'
  use Net::SIP ':alias';
  Packet-&gt;new( ... );             # Net::SIP::Packet-&gt;new( ... )
  # restrict rtp sockets from command line
  perl -MNet::SIP=rtp:4000-4010 program.pl
</pre> <h2>BUGS</h2>
<p>Support for TCP and SIPS and not or not fully implemented.</p> <h2>COPYRIGHT</h2>
<p>This module and are modules in the Net::SIP Hierarchy distributed together with this module are copyright (c) 2006-2013, Steffen Ullrich. All Rights Reserved. These modules are free software. They may be used, redistributed and/or modified under the same terms as Perl itself.</p>
