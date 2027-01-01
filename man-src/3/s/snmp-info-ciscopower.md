---
title: "SNMP::Info::CiscoPower(3)"
name: "snmp-info-ciscopower"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscopower/"
description: "SNMP::Info::CiscoPower – SNMP Interface to data stored in CISCO-POWER-ETHERNET-EXT-MIB."
---

<p>SNMP::Info::CiscoPower – SNMP Interface to data stored in CISCO-POWER-ETHERNET-EXT-MIB.</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $poe = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $poe-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>The Info::PowerEthernet class needs a per-device helper function to properly map the &quot;pethPsePortTable&quot; to &quot;ifIndex&quot; values. This class provides that helper, using <i>CISCO-POWER-ETHERNET-EXT-MIB</i>. It does not define any helpers for the extra values that this MIB contains.</p>
<p>Create or use a device subclass that inherit this class. Do not use directly.</p>
<p>For debugging purposes you can call this class directly as you would SNMP::Info</p>

<pre> my $poe = new SNMP::Info::CiscoPower (...);
</pre> <h3>Inherited Classes</h3>
<p>none.</p>
<p>Note that it requires that the device inherits from Info::Entity.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-POWER-ETHERNET-EXT-MIB</i></dt> 
 
<dt><i>CISCO-CDP-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>none.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Power Port Table</h3>
<dl> 
<dt>$poe-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Maps the &quot;pethPsePortTable&quot; to &quot;ifIndex&quot; by way of the <i>ENTITY-MIB</i>.</dd> 
<dt>$poe-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied by PoE ports, in milliwatts (&quot;cpeExtPsePortPwrConsumption&quot;)</dd>
</dl> <h3>CDP Port table</h3>
<dl> 
<dt>$poe-&gt;<b>peth_port_neg_power()</b></dt> 
<dd>Power negotiated using CDP, in milliwatts (&quot;cdpCachePowerConsumption&quot;)</dd>
</dl>
