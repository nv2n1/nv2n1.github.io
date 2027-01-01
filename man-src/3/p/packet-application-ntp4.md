---
title: "packet.application.ntp4(3)"
name: "packet-application-ntp4"
section: "3"
letter: "p"
url: "/docs/linux/man/3-packet-application-ntp4/"
description: "packet.application.ntp4 – NTP module"
---

<p>packet.application.ntp4 – NTP module</p> <h2>DESCRIPTION</h2>
<p>Decode NTP layer.</p>
<p>RFC 1059 Network Time Protocol (Version 1) RFC 1119 Network Time Protocol (Version 2) RFC 1305 Network Time Protocol (Version 3) RFC 5905 Network Time Protocol (Version 4)</p> <h2>CLASSES</h2> <h3>class NTP1(NTP4)</h3>
<pre>NTP4 object
Usage:
    from packet.application.ntp4 import NTP4
    # Decode NTP4 layer
    x = NTP4(pktt)
Object definition:
NTP4(
    leap       = int,    # Leap Indicator
    version    = int,    # NTP version
    mode       = int,    # Leap Indicator
    stratum    = int,    # Packet Stratum
    poll       = int,    # Maximum interval between successive messages
    precision  = float,  # Precision of system clock
    delay      = float,  # Root delay
    dispersion = float,  # Root dispersion
    refid      = string, # Reference ID
    tstamp     = float,  # Reference timestamp
    org_tstamp = float,  # Origin timestamp
    rec_tstamp = float,  # Receive timestamp
    xmt_tstamp = float,  # Transit timestamp
    fields     = list,   # Extension fields
    keyid      = int,    # Key identifier
    digest     = string, # Message digest
)
</pre> <h3>class NTP2(NTP4)</h3>
<pre>NTP4 object
Usage:
    from packet.application.ntp4 import NTP4
    # Decode NTP4 layer
    x = NTP4(pktt)
Object definition:
NTP4(
    leap       = int,    # Leap Indicator
    version    = int,    # NTP version
    mode       = int,    # Leap Indicator
    stratum    = int,    # Packet Stratum
    poll       = int,    # Maximum interval between successive messages
    precision  = float,  # Precision of system clock
    delay      = float,  # Root delay
    dispersion = float,  # Root dispersion
    refid      = string, # Reference ID
    tstamp     = float,  # Reference timestamp
    org_tstamp = float,  # Origin timestamp
    rec_tstamp = float,  # Receive timestamp
    xmt_tstamp = float,  # Transit timestamp
    fields     = list,   # Extension fields
    keyid      = int,    # Key identifier
    digest     = string, # Message digest
)
</pre> <h3>class NTP3(NTP4)</h3>
<pre>NTP4 object
Usage:
    from packet.application.ntp4 import NTP4
    # Decode NTP4 layer
    x = NTP4(pktt)
Object definition:
NTP4(
    leap       = int,    # Leap Indicator
    version    = int,    # NTP version
    mode       = int,    # Leap Indicator
    stratum    = int,    # Packet Stratum
    poll       = int,    # Maximum interval between successive messages
    precision  = float,  # Precision of system clock
    delay      = float,  # Root delay
    dispersion = float,  # Root dispersion
    refid      = string, # Reference ID
    tstamp     = float,  # Reference timestamp
    org_tstamp = float,  # Origin timestamp
    rec_tstamp = float,  # Receive timestamp
    xmt_tstamp = float,  # Transit timestamp
    fields     = list,   # Extension fields
    keyid      = int,    # Key identifier
    digest     = string, # Message digest
)
</pre> <h3>class NTP4(baseobj.BaseObj)</h3>
<pre>NTP4 object
Usage:
    from packet.application.ntp4 import NTP4
    # Decode NTP4 layer
    x = NTP4(pktt)
Object definition:
NTP4(
    leap       = int,    # Leap Indicator
    version    = int,    # NTP version
    mode       = int,    # Leap Indicator
    stratum    = int,    # Packet Stratum
    poll       = int,    # Maximum interval between successive messages
    precision  = float,  # Precision of system clock
    delay      = float,  # Root delay
    dispersion = float,  # Root dispersion
    refid      = string, # Reference ID
    tstamp     = float,  # Reference timestamp
    org_tstamp = float,  # Origin timestamp
    rec_tstamp = float,  # Receive timestamp
    xmt_tstamp = float,  # Transit timestamp
    fields     = list,   # Extension fields
    keyid      = int,    # Key identifier
    digest     = string, # Message digest
)
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, pktt)</b>
Constructor
Initialize object's private data.
</pre> <dl> 
<dt><b>pktt:</b></dt> 
<dd> <pre>Packet trace object (packet.pktt.Pktt) so this layer has
access to the parent layers.</pre> </dd>
</dl>  <h3>class NTPExtField(baseobj.BaseObj)</h3>
<pre>NTP extension field
</pre>
<pre><b>Methods defined here:</b>
---------------------</pre>
<pre><b>__init__(self, unpack)</b>
Constructor which takes the Unpack object as input</pre> <h3>class NTP_TimeStamp(packet.utils.DateStr)</h3>
<pre>NTP timestamp
</pre> <h3>class ntp4_mode(packet.utils.Enum)</h3>
<pre>enum ntp4_mode
</pre> <h2>FUNCTIONS</h2>
<pre><b>NTP(pktt)</b>
Wrapper function to select correct NTP object</pre>
<pre><b>ntp_timestamp(unpack)</b>
Get NTP timestamp</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-baseobj/">baseobj</a>(3),</b> <b><a href="/docs/linux/man/3-packet-utils/">packet.utils</a>(3)</b></p>
 <h2>BUGS</h2>
<p>No known bugs.</p> <h2>AUTHOR</h2>
<p>Jorge Mora (mora@netapp.com)</p>
