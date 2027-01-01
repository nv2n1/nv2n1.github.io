---
title: "SNMP::Info::Layer2::Catalyst(3)"
name: "snmp-info-layer2-catalyst"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-catalyst/"
description: "SNMP::Info::Layer2::Catalyst – SNMP Interface to Cisco Catalyst devices running Catalyst OS."
---

<p>SNMP::Info::Layer2::Catalyst – SNMP Interface to Cisco Catalyst devices running Catalyst OS.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $cat = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $cat-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info subclass to provide information for Cisco Catalyst series switches running CatOS.</p>
<p>This class includes the Catalyst 2920, 4000, 5000, 6000 (hybrid mode) families.</p>
<p>This subclass is not for all devices that have the name Catalyst. Note that some Catalyst switches run IOS, like the 2900 and 3550 families. Cisco Catalyst 1900 switches use their own MIB and have a separate subclass. Use the method above to have SNMP::Info determine the appropriate subclass before using this class directly.</p>
<p>See <b>SNMP::Info::device_type()</b> for specifics.</p>
<p>Note: Some older Catalyst switches will only talk SNMP version 1. Some newer ones will not return all their data if connected via Version 1.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $cat = new SNMP::Info::Layer2::Catalyst(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2::Cisco</dt> 
 
<dt>SNMP::Info::CiscoStack</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer2::Cisco for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStack for its own MIB requirements.</p> </dd>
</dl>
<p>These MIBs are found in the standard v2 MIBs from Cisco.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cat-&gt;<b>os()</b></dt> 
<dd>Returns 'catalyst'</dd> 
<dt>$cat-&gt;<b>os_ver()</b></dt> 
<dd>Tries to use the value from SNMP::Info::CiscoStats-&gt;<b>os_ver()</b> and if it fails it grabs $cat-&gt;<b>m_swver()</b>-&gt;{1} and uses that.</dd> 
<dt>$cat-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd> 
<dt>$cat-&gt;<b>cisco_comm_indexing()</b></dt> 
<dd>Returns 1. Use vlan indexing.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2::Cisco</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2::Cisco for details.</p> <h3>Global Methods imported from SNMP::Info::CiscoStack</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStack for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$cat-&gt;<b>interfaces()</b></dt> 
<dd>Returns the map between SNMP Interface Identifier (iid) and physical port name.</dd> 
<dt>$cat-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to hash of iid to human set name. <p>&quot;portName&quot;</p> </dd> 
<dt>$cat-&gt;<b>i_physical()</b></dt> 
<dd>Returns a map to IID for ports that are physical ports, not vlans, etc.</dd> 
<dt>$cat-&gt;<b>bp_index()</b></dt> 
<dd>Returns reference to hash of bridge port table entries map back to interface identifier (iid) <p>Crosses (&quot;portCrossIndex&quot;) to (&quot;portIfIndex&quot;) since some devices seem to have problems with <i>BRIDGE-MIB</i></p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2::Cisco</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2::Cisco for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStack</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStack for details.</p>
