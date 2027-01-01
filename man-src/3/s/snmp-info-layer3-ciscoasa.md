---
title: "SNMP::Info::Layer3::CiscoASA(3)"
name: "snmp-info-layer3-ciscoasa"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-ciscoasa/"
description: "SNMP::Info::Layer3::CiscoASA – Cisco Adaptive Security Appliance"
---

<p>SNMP::Info::Layer3::CiscoASA – Cisco Adaptive Security Appliance</p> <h2>AUTHOR</h2>
<p>Moe Kraus</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $asa = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $asa-&gt;class();
 print "SNMP::Info determined this device to fall under subclass: $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Cisco ASA Devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStats for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$asa-&gt;<b>b_mac()</b></dt> 
<dd>Returns base mac. Overrides base mac function in SNMP::Info::Layer3.</dd> 
<dt>$asa-&gt;<b>i_description()</b></dt> 
<dd>Overrides base interface description function in SNMP::Info to return the configured interface name instead of &quot;Adaptive Security Appliance '$configured interface name' interface&quot;.</dd> 
<dt>$asa-&gt;<b>parse_inetaddress()</b></dt> 
<dd>Overrides base IPv6 method &quot;parse_inetaddress&quot; in SNMP::Info::IPv6 because Cisco ASA doesn't conform to RFC4001 4.1 because it is missing the number of octets. Instead it is indexed like the CISCO-IETF-IP-MIB.</dd>
</dl> <h3>Globals imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
