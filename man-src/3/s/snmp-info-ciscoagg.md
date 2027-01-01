---
title: "SNMP::Info::CiscoAgg(3)"
name: "snmp-info-ciscoagg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-ciscoagg/"
description: "SNMP::Info::CiscoAgg – SNMP Interface to Cisco Aggregated Links"
---

<p>SNMP::Info::CiscoAgg – SNMP Interface to Cisco Aggregated Links</p> <h2>AUTHOR</h2>
<p>SNMP::Info Developers</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $info = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $info-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>This class provides access to Aggregated Links configuration on Cisco devices. It combines Cisco PAgP, Cisco proprietary info and IEEE 802.3ad information.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>SNMP::Info::IEEE802dot3ad</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>CISCO-PAGP-MIB</i></dt> 
 
<dt><i>CISCO-LAG-MIB</i></dt> 
 
<dt><i>CISCO-IF-EXTENSION-MIB</i></dt> 

</dl> <h2>TABLE METHODS</h2>
<dl> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd> 
<dt>&quot;agg_ports_cisco&quot;</dt> 
<dd>Implements the cisco LAG info retrieval. Merged into &quot;agg_ports&quot; data automatically. Will fetch all members of &quot;clagAggPortListInterfaceIndexList&quot; even if they are not running an aggregation protocol.</dd> 
<dt>&quot;agg_ports_pagp&quot;</dt> 
<dd>Implements the PAgP LAG info retrieval. Merged into &quot;agg_ports&quot; data automatically.</dd> 
<dt>&quot;agg_ports_propvirtual&quot;</dt> 
<dd>A version of SNMP::Info::Aggregate::agg_ports_ifstack that inspects only ports of type propVirtual. You still need to use agg_ports_ifstack.</dd> 
<dt>&quot;lag_members&quot;</dt> 
<dd>Mimics &quot;ad_lag_ports&quot; from SNMP::Info::IEEE802dot3ad but based on ifindex instead of instead of bp_index.</dd>
</dl> <h3>OVERRIDES</h3>
<dl> 
<dt>&quot;agg_ports_lag&quot;</dt> 
<dd>This will retrieve LAG ports based on &quot;dot3adAggPortSelectedAggID&quot; data. It will be merged into &quot;agg_ports&quot; data.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h2>MUNGES</h2>
<dl> 
<dt>&quot;munge_port_ifindex&quot;</dt> 
<dd>Takes &quot;clagAggPortListInterfaceIndexList&quot;, uses the index as master port, then returns all members as ifindex. Works with single or multiple slaves to a master.</dd>
</dl>
