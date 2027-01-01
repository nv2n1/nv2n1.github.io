---
title: "packet.application.dns(3)"
name: "packet-application-dns"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-application-dns/"
description: "packet.application.dns – DNS module"
---

<p>packet.application.dns – DNS module</p> <h2>DESCRIPTION</h2>
<p>Decode DNS layer.</p>
<p>RFC 1035 Domain Names - Implementation and Specification RFC 2671 Extension Mechanisms for DNS (EDNS0) RFC 4034 Resource Records for the DNS Security Extensions RFC 4035 Protocol Modifications for the DNS Security Extensions RFC 4255 Using DNS to Securely Publish Secure Shell (SSH) Key Fingerprints</p> <h2>CLASSES</h2> <h3>class DNS(baseobj.BaseObj)</h3>
<pre>DNS object
Usage:
    from packet.application.dns import DNS
    # Decode DNS layer
    x = DNS(pktt, proto)
Object definition:
DNS(
    id          = int,  # Query Identifier
    QR          = int,  # Packet Type (QUERY or REPLY)
    opcode      = int,  # Query Type
    AA          = int,  # Authoritative Answer
    TC          = int,  # Truncated Response
    RD          = int,  # Recursion Desired
    RA          = int,  # Recursion Available
    AD          = int,  # Authentic Data
    CD          = int,  # Checking Disabled
    rcode       = int,  # Response Code
    version     = int,  # Version (EDNS0)
    udpsize     = int,  # UDP Payload Size (EDNS0)
    options     = list, # Options (EDNS0)
    qdcount     = int,  # Number of Queries
    ancount     = int,  # Number of Answers
    nscount     = int,  # Number of Authority Records
    arcount     = int,  # Number of Additional Records
    queries     = list, # List of Queries
    answers     = list, # List of Answers
    authorities = list, # List of Authority Records
    additional  = list, # List of Additional Records
)
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__bool__(self)</b>
Truth value testing for the built-in operation bool()</pre>
<pre><b>__init__(self, pktt, proto)</b>
Constructor
Initialize object's private data.
</pre> <dl> 
<dt><b>pktt:</b></dt> 
<dd> <pre>Packet trace object (packet.pktt.Pktt) so this layer has
access to the parent layers.</pre> </dd> 
<dt><b>proto:</b></dt> 
<dd> <pre>Transport layer protocol.</pre> </dd>
</dl>  <h3>class Option(baseobj.BaseObj)</h3>
<pre>Option object
</pre> <h3>class Query(baseobj.BaseObj)</h3>
<pre>Query object
</pre> <h3>class Resource(baseobj.BaseObj)</h3>
<pre>Resource object
</pre> <h3>class dns_algorithm(packet.utils.Enum)</h3>
<pre>enum dns_algorithm
</pre> <h3>class dns_class(packet.utils.Enum)</h3>
<pre>enum dns_class
</pre> <h3>class dns_fptype(packet.utils.Enum)</h3>
<pre>enum dns_fptype
</pre> <h3>class dns_opcode(packet.utils.Enum)</h3>
<pre>enum dns_opcode
</pre> <h3>class dns_query(packet.utils.Enum)</h3>
<pre>enum dns_query
</pre> <h3>class dns_rcode(packet.utils.Enum)</h3>
<pre>enum dns_rcode
</pre> <h3>class dns_type(packet.utils.Enum)</h3>
<pre>enum dns_type
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b>packet.application.dns_const(3),</b> <b><a href="/docs/linux/man/3-packet-internet-ipv6addr/">packet.internet.ipv6addr</a>(3),</b> <b><a href="/docs/linux/man/3-packet-unpack/">packet.unpack</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
