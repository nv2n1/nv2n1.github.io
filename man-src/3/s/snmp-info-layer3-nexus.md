---
title: "SNMP::Info::Layer3::Nexus(3)"
name: "snmp-info-layer3-nexus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-nexus/"
description: "SNMP::Info::Layer3::Nexus – SNMP Interface to Cisco Nexus Switches running NX-OS"
---

<p>SNMP::Info::Layer3::Nexus – SNMP Interface to Cisco Nexus Switches running NX-OS</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $nexus = new SNMP::Info(
                                                AutoSpecify =&gt; 1,
                                                Debug       =&gt; 1,
                                                # These arguments are passed directly to SNMP::Session
                                                DestHost    =&gt; 'myswitch',
                                                Community   =&gt; 'public',
                                                Version     =&gt; 2
                                                )
        or die "Can't connect to DestHost.\n";
 my $class      = $nexus-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Cisco Nexus Switches running NX-OS.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $nexus = new SNMP::Info::Layer3::Nexus(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3::CiscoSwitch</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-ENTITY-VENDORTYPE-OID-MIB</i></dt> 
 
<dt><i>CISCO-CONTEXT-MAPPING-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3::CiscoSwitch for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return a scalar value from SNMP</p>
<dl> 
<dt>$nexus-&gt;<b>os()</b></dt> 
<dd>Returns 'nx-os'</dd> 
<dt>$nexus-&gt;<b>os_ver()</b></dt> 
<dd>Returns operating system version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$nexus-&gt;<b>serial()</b></dt> 
<dd>Returns the serial number of the chassis from <i>ENTITY-MIB</i>.</dd> 
<dt>$nexus-&gt;<b>model()</b></dt> 
<dd>Tries to reference $nexus-&gt;<b>id()</b> to <i>CISCO-ENTITY-VENDORTYPE-OID-MIB</i> <p>Removes 'cevChassis' for readability.</p> </dd> 
<dt>$nexus-&gt;<b>mac()</b></dt> 
<dd>&quot;dot1dBaseBridgeAddress&quot;</dd>
</dl> <h3>Overrides</h3>
<p><i>IP Address Table</i></p>
<p>Each entry in this table is an IP address in use on this device. Some versions do not index the table with the IPv4 address in accordance with the MIB definition, these overrides correct that behavior.</p>
<p>Also, the table is augmented with IP addresses in use by UDP sockets on the device, as determined by checking <i>RFC1213-MIB::udpLocalAddress</i>. Valid addresses from this table (any IPv4 that is not localhost, 0.0.0.0, Class D (multicast) or Class E (experimental) are added as a /32 on interface ID 0. This is a workaround to determine possible VPC Keepalive IP addresses on the device, which are probably advertised by CDP/LLDP to neighbors.</p>
<dl> 
<dt>$nexus-&gt;<b>ip_index()</b></dt> 
<dd>Maps the IP Table to the IID <p>(&quot;ipAdEntIfIndex&quot;)</p> </dd> 
<dt>$nexus-&gt;<b>ip_table()</b></dt> 
<dd>Maps the Table to the IP address <p>(&quot;ipAdEntAddr&quot;)</p> </dd> 
<dt>$nexus-&gt;<b>ip_netmask()</b></dt> 
<dd>Gives netmask setting for IP table entry. <p>(&quot;ipAdEntNetMask&quot;)</p> </dd> 
<dt>$nexus-&gt;<b>ip_broadcast()</b></dt> 
<dd>Gives broadcast address for IP table entry. <p>(&quot;ipAdEntBcastAddr&quot;)</p> </dd> 
<dt>$nexus-&gt;<b>lldp_lport_desc()</b></dt> 
<dd>On nx-os 6 only this will return data from &quot;lldpLocPortId&quot; instead of the expected &quot;lldpLocPortDesc&quot;. For all other nx-os versions uses the function from SNMP::Info::LLDP.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3::CiscoSwitch</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3::CiscoSwitch for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3::CiscoSwitch</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3::CiscoSwitch for details.</p>
