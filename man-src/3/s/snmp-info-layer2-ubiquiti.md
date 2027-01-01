---
title: "SNMP::Info::Layer2::Ubiquiti(3)"
name: "snmp-info-layer2-ubiquiti"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-ubiquiti/"
description: "SNMP::Info::Layer2::Ubiquiti – SNMP Interface to Ubiquiti Access Points"
---

<p>SNMP::Info::Layer2::Ubiquiti – SNMP Interface to Ubiquiti Access Points</p> <h2>AUTHOR</h2>
<p>Max Kosmach</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ubnt = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $ubnt-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from Ubiquiti Access Point through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::IEEE802dot11</dt> 

</dl> <h3>Required MIBs</h3>
<p>None.</p> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::IEEE802dot11 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ubnt-&gt;<b>vendor()</b></dt> 
<dd>Returns 'ubiquiti'</dd> 
<dt>$ubnt-&gt;<b>model()</b></dt> 
<dd>Returns the model extracted from &quot;dot11manufacturerProductName&quot;, with fallback to some complex logic for EdgeMax devices</dd> 
<dt>$ubnt-&gt;<b>serial()</b></dt> 
<dd>Serial Number.</dd> 
<dt>$ubnt-&gt;<b>mac()</b></dt> 
<dd>Bridge MAC address.</dd> 
<dt>$ubnt-&gt;<b>os()</b></dt> 
<dd>Returns &quot;AirOS&quot;, &quot;UniFi&quot; or &quot;EdgeOS&quot; depending on model.</dd> 
<dt>$ubnt-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;dot11manufacturerProductVersion&quot;, with fallback to description splitting for EdgeMax devices</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Global Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::IEEE802dot11 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$ubnt-&gt;<b>interfaces()</b></dt> 
<dd>Uses the <b>i_name()</b> field.</dd> 
<dt>$ubnt-&gt;<b>i_ignore()</b></dt> 
<dd>Ignores interfaces with &quot;CPU Interface&quot; in them.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::IEEE802dot11 for details.</p>
