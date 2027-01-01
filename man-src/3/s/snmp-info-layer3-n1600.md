---
title: "SNMP::Info::Layer3::N1600(3)"
name: "snmp-info-layer3-n1600"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-n1600/"
description: "SNMP::Info::Layer3::N1600 – SNMP Interface to Avaya/Nortel 16XX Network Devices"
---

<p>SNMP::Info::Layer3::N1600 – SNMP Interface to Avaya/Nortel 16XX Network Devices</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $n1600 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 1
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $n1600-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Avaya/Nortel N16XX device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::SONMP</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>SWL2MGMT-MIB</i></dt> 
 
<dt><i>RAPID-CITY</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See classes listed above for their required MIBs.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$n1600-&gt;bulkwalk_no</dt> 
<dd>Return 1. Bulkwalk is currently turned off for this class.</dd> 
<dt>$n1600-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $n1600-&gt;<b>id()</b> against the <i>RAPID-CITY-MIB</i> and then parses out &quot;rcA&quot;.</dd> 
<dt>$n1600-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$n1600-&gt;<b>os()</b></dt> 
<dd>Returns 'passport'</dd> 
<dt>$n1600-&gt;<b>os_ver()</b></dt> 
<dd>Returns os version extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$n1600-&gt;<b>index_factor()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Number representing the number of ports reserved per slot within the device MIB. <p>Returns 64 since largest switch has 48 ports. Since these switches can not stack, the only requirement to reserve more than the max number of ports.</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::SONMP</h3>
<p>See documentation in SNMP::SONMP::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$n1600-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to hash of interface names to iids. <p>Places a 1 in front of index number. This is required for compatibility with SNMP::Info::SONMP.</p> </dd> 
<dt>$n1600-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of interface operational link duplex status.</dd> 
<dt>$n1600-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of interface administrative link duplex status.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p>
