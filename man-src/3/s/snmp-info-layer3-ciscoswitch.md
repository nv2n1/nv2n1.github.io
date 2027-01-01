---
title: "SNMP::Info::Layer3::CiscoSwitch(3)"
name: "snmp-info-layer3-ciscoswitch"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-ciscoswitch/"
description: "SNMP::Info::Layer3::CiscoSwitch – Base class for L3 Cisco switches"
---

<p>SNMP::Info::Layer3::CiscoSwitch – Base class for L3 Cisco switches</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $switch = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $switch-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Base subclass for Cisco Layer 2/3 Switches.</p>
<p>These devices have switch specific characteristics beyond those in traditional routers covered by SNMP::Info::Layer3::Cisco. For example, port security interface information from SNMP::Info::CiscoPortSecurity.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $swich = new SNMP::Info::Layer3::CiscoSwitch(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CiscoAgg</dt> 
 
<dt>SNMP::Info::CiscoPortSecurity</dt> 
 
<dt>SNMP::Info::Layer3::Cisco</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::CiscoAgg for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoPortSecurity for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3::Cisco for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$switch-&gt;<b>cisco_comm_indexing()</b></dt> 
<dd>Returns 1. Use vlan indexing.</dd>
</dl> <h3>Globals imported from SNMP::Info::CiscoPortSecurity</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoPortSecurity for details.</p> <h3>Globals imported from SNMP::Info::Layer3::Cisco</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3::Cisco for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::CiscoAgg</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoAgg for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoPortSecurity</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoPortSecurity for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3::Cisco</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3::Cisco for details.</p>
