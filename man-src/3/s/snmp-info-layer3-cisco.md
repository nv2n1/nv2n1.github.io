---
title: "SNMP::Info::Layer3::Cisco(3)"
name: "snmp-info-layer3-cisco"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-cisco/"
description: "SNMP::Info::Layer3::Cisco – SNMP Interface to L3 and L2+L3 IOS Cisco Device that are not covered in other classes and the base L3 Cisco class for other device specific L3 Cisco classes."
---

<p>SNMP::Info::Layer3::Cisco – SNMP Interface to L3 and L2+L3 IOS Cisco Device that are not covered in other classes and the base L3 Cisco class for other device specific L3 Cisco classes.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $cisco = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $cisco-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Generic Cisco Routers running IOS and the base L3 Cisco class for other device specific L3 Cisco classes.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CiscoVTP</dt> 
 
<dt>SNMP::Info::CDP</dt> 
 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::CiscoRTT</dt> 
 
<dt>SNMP::Info::CiscoQOS</dt> 
 
<dt>SNMP::Info::CiscoConfig</dt> 
 
<dt>SNMP::Info::CiscoPower</dt> 
 
<dt>SNMP::Info::CiscoStpExtensions</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-EIGRP-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::CiscoVTP for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::CDP for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStats for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoRTT for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoQOS for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoConfig for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoPower for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStpExtensions for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cisco-&gt;<b>eigrp_id()</b></dt> 
<dd>(&quot;cEigrpAsRouterId&quot;)</dd> 
<dt>$switch-&gt;<b>cisco_comm_indexing()</b></dt> 
<dd>Returns 1 when the device is likely to need vlan indexing. Determined by checking &quot;vtpVersion&quot;.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::CiscoVTP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoVTP for details.</p> <h3>Globals imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CDP for details.</p> <h3>Globals imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Globals imported from SNMP::Info::CiscoRTT</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoRTT for details.</p> <h3>Globals imported from SNMP::Info::CiscoQOS</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoQOS for details.</p> <h3>Globals imported from SNMP::Info::CiscoConfig</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoConfig for details.</p> <h3>Globals imported from SNMP::Info::CiscoPower</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoPower for details.</p> <h3>Globals imported from SNMP::Info::CiscoStpExtensions</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStpExtensions for details.</p> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$cisco-&gt;<b>eigrp_peers()</b></dt> 
<dd>Returns EIGRP peer IP addresses <p>(&quot;cEigrpPeerAddr&quot;)</p> </dd> 
<dt>$cisco-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the PVID or default VLAN.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::CiscoVTP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoVTP for details.</p> <h3>Table Methods imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CDP for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoRTT</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoRTT for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoQOS</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoQOS for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoConfig</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoConfig for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoPower</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoPower for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStpExtensions</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStpExtensions for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
