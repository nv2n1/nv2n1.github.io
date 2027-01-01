---
title: "SNMP::Info::Layer3::ExtremeWing(3)"
name: "snmp-info-layer3-extremewing"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-extremewing/"
description: "SNMP::Info::Layer3::ExtremeWing – SNMP Interface to Extreme WiNG APs"
---

<p>SNMP::Info::Layer3::ExtremeWing – SNMP Interface to Extreme WiNG APs</p> <h2>AUTHORS</h2>
<p>Nick Nauwelaerts, Christian Ramseyer and Netdisco Contributors</p> <h2>SYNOPSIS</h2>
<pre><code>    # Let SNMP::Info determine the correct subclass for you.
    my $self = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class      = $self-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Extreme WiNG APs</p>
<p>WiNG APs have a full entity mib, on all the models we tested in 2024 there is a single chassis entry at index 4000. This class returns the relevant bits from this index.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>WING-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$self-&gt;<b>os()</b></dt> 
<dd>Returns 'WiNG'.</dd> 
<dt>$self-&gt;<b>os_ver()</b></dt> 
<dd>Returns the os version extracted from &quot;entPhysicalSoftwareRev&quot;.</dd> 
<dt>$self-&gt;<b>vendor()</b></dt> 
<dd>Returns the value from &quot;entPhysicalMfgName&quot;.</dd> 
<dt>$self-<b>model()</b></dt> 
<dd>Returns the value from &quot;entPhysicalModelName&quot;.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
