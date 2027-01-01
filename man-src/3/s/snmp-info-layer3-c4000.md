---
title: "SNMP::Info::Layer3::C4000(3)"
name: "snmp-info-layer3-c4000"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-c4000/"
description: "SNMP::Info::Layer3::C4000 – SNMP Interface to Cisco Catalyst 4000 Layer 2/3 Switches running IOS"
---

<p>SNMP::Info::Layer3::C4000 – SNMP Interface to Cisco Catalyst 4000 Layer 2/3 Switches running IOS</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $c4000 = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $c4000-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Cisco Catalyst 4000 Layer 2/3 Switches.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3::CiscoSwitch</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3::CiscoSwitch for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$c4000-&gt;<b>fan()</b></dt> 
<dd>Returns fan status</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3::CiscoSwitch</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3::CiscoSwitch for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$c4000-&gt;<b>i_duplex()</b></dt> 
<dd>Parses mau_index and mau_link to return the duplex information for interfaces.</dd> 
<dt>$c4000-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Parses &quot;mac_index&quot;,&quot;mau_autostat&quot;,&quot;mau_type_admin&quot; in order to find the admin duplex setting for all the interfaces. <p>Returns either (auto,full,half).</p> </dd> 
<dt>$c4000-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns administrative speed for interfaces.</dd> 
<dt>$c4000-&gt;set_i_speed_admin(speed, ifIndex)</dt> 
<dd>Sets port speed, must be supplied with speed and port &quot;ifIndex&quot;. <p>Speed choices are '10', '100', '1000', 'auto'.</p> </dd> 
<dt>$c4000-&gt;set_i_duplex_admin(duplex, ifIndex)</dt> 
<dd>Sets port duplex, must be supplied with duplex and port &quot;ifIndex&quot;. <p>Duplex choices are 'auto', 'half', 'full'.</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3::CiscoSwitch</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3::CiscoSwitch for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p>
