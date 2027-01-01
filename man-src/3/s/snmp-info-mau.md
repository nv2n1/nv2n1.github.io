---
title: "SNMP::Info::MAU(3)"
name: "snmp-info-mau"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-mau/"
description: "SNMP::Info::MAU – SNMP Interface to Medium Attachment Unit (MAU) MIB (RFC 2668) via SNMP"
---

<p>SNMP::Info::MAU – SNMP Interface to Medium Attachment Unit (MAU) MIB (RFC 2668) via SNMP</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> my $mau = new SNMP::Info (
                             AutoSpecify =&gt; 1,
                             Debug       =&gt; 1,
                             DestHost    =&gt; 'hpswitch',
                             Community   =&gt; 'public',
                             Version     =&gt; 2
                           );
 my $class = $mau-&gt;class();
 print " Using device sub class : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::MAU is a subclass of SNMP::Info that supplies access to the <i>MAU-MIB</i> (RFC 2668). This MIB is sometimes implemented on Layer 2 network devices. MAU = Medium Attachment Unit.</p>
<p>The MAU table contains link and duplex info for the port itself and the device connected to that port.</p>
<p>Normally you use or create a subclass of SNMP::Info that inherits this one. Do not use directly.</p>
<p>For debugging purposes call the class directly as you would SNMP::Info</p>

<pre> my $mau = new SNMP::Info::MAU(...);
</pre> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>MAU-MIB</i></dt> 
 
<dt><i>IANA-MAU-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>None</dt> 

</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$mau-&gt;<b>mau_i_duplex()</b></dt> 
<dd>Parses mau_index and mau_link to return the duplex information for interfaces.</dd> 
<dt>$mau-&gt;<b>mau_i_duplex_admin()</b></dt> 
<dd>Parses &quot;mac_index&quot;,&quot;mau_autostat&quot;,&quot;mau_type_admin&quot; in order to find the admin duplex setting for all the interfaces. <p>Returns either (auto,full,half).</p> </dd> 
<dt>$mau-&gt;<b>mau_i_duplex_admin_old()</b></dt> 
<dd>Called by <b>mau_i_duplex_admin()</b> if &quot;mau_type_admin&quot; is empty. Parses &quot;mau_index&quot;,&quot;mau_autostat&quot;,&quot;mau_autosent&quot; in order to find the admin duplex setting for all the interfaces. <p>Returns either (auto,none,full,half).</p> </dd> 
<dt>$mau-&gt;<b>mau_i_speed_admin()</b></dt> 
<dd>Returns admin speed setting for all the interfaces.</dd>
</dl> <h3>MAU Interface Table Methods</h3>
<dl> 
<dt>$mau-&gt;<b>mau_index()</b> - Returns a list of interfaces and their index in the MAU IF Table.</dt> 
<dd>(&quot;ifMauIfIndex&quot;)</dd> 
<dt>$mau-&gt;<b>mau_link()</b> - Returns the type of Media Access used.</dt> 
<dd> <pre>    This is essentially the type of link in use.
    eg. dot3MauType100BaseTXFD - 100BaseT at Full Duplex
    </pre> <p>(&quot;ifMauType&quot;)</p> </dd> 
<dt>$mau-&gt;<b>mau_status()</b> - Returns the admin link condition as</dt> 
<dd> <pre>    1 - other
    2 - unknown
    3 - operational
    4 - standby
    5 - shutdown
    6 - reset
    </pre> <p>Use 5 and !5 to see if the link is up or down on the admin side.</p> <p>(&quot;ifMauStatus&quot;)</p> </dd> 
<dt>$mau-&gt;<b>mau_up()</b> - Returns the current link condition</dt> 
<dd> <pre> (C&lt;ifMauMediaAvailable&gt;)
    </pre> </dd> 
<dt>$mau-&gt;<b>mau_type()</b> - Returns a 32bit string reporting the capabilities of the port from a MAU POV.</dt> 
<dd> <pre>  Directly from F&lt;MAU-MIB&gt; :
          Bit   Capability
            0      other or unknown
            1      AUI
            2      10BASE-5
            3      FOIRL
            4      10BASE-2
            5      10BASE-T duplex mode unknown
            6      10BASE-FP
            7      10BASE-FB
            8      10BASE-FL duplex mode unknown
            9      10BROAD36
           10      10BASE-T  half duplex mode
           11      10BASE-T  full duplex mode
           12      10BASE-FL half duplex mode
           13      10BASE-FL full duplex mode
           14      100BASE-T4
           15      100BASE-TX half duplex mode
           16      100BASE-TX full duplex mode
           17      100BASE-FX half duplex mode
           18      100BASE-FX full duplex mode
           19      100BASE-T2 half duplex mode
           20      100BASE-T2 full duplex mode
    </pre> <p>(&quot;ifMauTypeList&quot;)</p> </dd> 
<dt>$mau-&gt;<b>mau_type_admin()</b></dt> 
<dd>(&quot;ifMauDefaultType&quot;)</dd> 
<dt>$mau-&gt;<b>mau_auto()</b> - Indicates whether or not auto-negotiation is supported.</dt> 
<dd>(&quot;ifMauAutoNegSupported&quot;)</dd> 
<dt>$mau-&gt;<b>mau_autostat()</b> - Returns status of auto-negotiation mode for ports.</dt> 
<dd>(&quot;ifMauAutoNegAdminStatus&quot;)</dd> 
<dt>$mau-&gt;<b>mau_autosent()</b> - Returns a 32 bit bit-string representing the capabilities we are broadcasting on that port</dt> 
<dd> <pre>    Uses the same decoder as $mau-&gt;mau_type().
    </pre> <p>(&quot;ifMauAutoNegCapAdvertised&quot;)</p> </dd> 
<dt>$mau-&gt;<b>mau_autorec()</b> - Returns a 32 bit bit-string representing the capabilities of the device on the other end.</dt> 
<dd> <pre>    Uses the same decoder as $mau-&gt;mau_type().
    </pre> <p>(&quot;ifMauAutoNegCapReceived&quot;)</p> </dd>
</dl> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$mau-&gt;mau_set_i_speed_admin(speed, ifIndex)</dt> 
<dd>Sets port speed, must be supplied with speed and port &quot;ifIndex&quot;. <p>Note that this method has some limitations since there is no way to reliably set the port speed independently of the port duplex setting on certain devices, notably the Cisco Cat4k series.</p> <p>Speed choices are '10', '100', '1000', 'auto'.</p> </dd> 
<dt>$mau-&gt;mau_set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd>Sets port duplex, must be supplied with duplex and port &quot;ifIndex&quot;. <p>Note that this method has some limitations since there is no way to reliably set the port duplex independently of the port speed setting on certain devices, notably the Cisco Cat4k series.</p> <p>Duplex choices are 'auto', 'half', 'full'.</p> </dd> 
<dt>$mau-&gt;mau_set_i_speed_duplex_admin(speed, duplex, ifIndex)</dt> 
<dd>Sets port speed and duplex settings, must be supplied with speed, duplex and port &quot;ifIndex&quot;. <p>Accepts the following values for speed and duplex:</p>  <pre>        Speed/Duplex
        ------------
        auto/auto (this is a special case)
        10/half
        10/full
        100/half
        100/full
        1000/half
        1000/full
    </pre> </dd>
</dl> <h2>Utility Functions</h2>
<dl> 
<dt><b>munge_int2bin()</b> - Unpacks an integer into a 32bit bit string.</dt> 
 
<dt>$mau-&gt;_isfullduplex(bitstring)</dt> 
<dd> <pre>    Boolean. Checks to see if any of the full_duplex types from mau_type()
    are     high.  Currently bits 11,13,16,18,20.
    </pre> </dd> 
<dt>$mau-&gt;_ishalfduplex(bitstring)</dt> 
<dd> <pre>    Boolean.  Checks to see if any of the half_duplex types from mau_type()
    are high.  Currently bits 10,12,15,17,19.
    </pre> </dd>
</dl>
