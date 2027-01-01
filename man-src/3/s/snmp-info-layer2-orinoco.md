---
title: "SNMP::Info::Layer2::Orinoco(3)"
name: "snmp-info-layer2-orinoco"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-orinoco/"
description: "SNMP::Info::Layer2::Orinoco – SNMP Interface to Orinoco Series Access Points"
---

<p>SNMP::Info::Layer2::Orinoco – SNMP Interface to Orinoco Series Access Points</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $orinoco = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $orinoco-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from Orinoco Access Point through SNMP. Orinoco devices have been manufactured by Proxim, Agere, and Lucent.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::IEEE802dot11</dt> 

</dl> <h3>Required MIBs</h3>
<p>None.</p> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::IEEE802dot11 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$orinoco-&gt;<b>vendor()</b></dt> 
<dd>Returns 'proxim'</dd> 
<dt>$orinoco-&gt;<b>model()</b></dt> 
<dd>Returns the model extracted from &quot;sysDescr&quot;.</dd> 
<dt>$orinoco-&gt;<b>os()</b></dt> 
<dd>Returns 'orinoco'</dd> 
<dt>$orinoco-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$orinoco-&gt;<b>os_bin()</b></dt> 
<dd>Returns the firmware version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$orinoco-&gt;<b>serial()</b></dt> 
<dd>Returns the serial number extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Global Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::IEEE802dot11 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$orinoco-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to physical ports.</dd> 
<dt>$orinoco-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash of IIDs to ignore.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot11</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::IEEE802dot11 for details.</p>
