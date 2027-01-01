---
title: "SNMP::Info::Layer3::DLink(3)"
name: "snmp-info-layer3-dlink"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-dlink/"
description: "SNMP::Info::Layer3::DLink – SNMP Interface to DLink Devices"
---

<p>SNMP::Info::Layer3::DLink – SNMP Interface to DLink Devices</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $dlink = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $dlink-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for DLink devices.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>DLINK-ID-REC-MIB</i></dt> 
 
<dt><i>SWPRIMGMT-DES3200-MIB</i></dt> 
 
<dt><i>SWPRIMGMT-DES30XXP-MIB</i></dt> 
 
<dt><i>SWPRIMGMT-DES1228ME-MIB</i></dt> 
 
<dt><i>SWDES3528-52PRIMGMT-MIB</i></dt> 
 
<dt><i>DES-1210-28-AX</i></dt> 
 
<dt><i>DES-1210-10MEbx</i></dt> 
 
<dt><i>DES-1210-26MEbx</i></dt> 
 
<dt><i>DES-1210-52-BX</i></dt> 
 
<dt><i>DES-1210-52-CX</i></dt> 
 
<dt><i>DGS-1210-24-AX</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$dlink-&gt;<b>layers()</b></dt> 
<dd>Makes sure to always report layer 2 and 3.</dd> 
<dt>$dlink-&gt;<b>model()</b></dt> 
<dd>Returns the ID or else description.</dd> 
<dt>$dlink-&gt;<b>vendor()</b></dt> 
<dd>Returns 'dlink'.</dd> 
<dt>$dlink-&gt;<b>serial()</b></dt> 
<dd>Returns serial number.</dd> 
<dt>$dlink-&gt;<b>fwver()</b></dt> 
<dd>Returns the firmware version.</dd> 
<dt>$dlink-&gt;<b>hwver()</b></dt> 
<dd>Returns the hardware version.</dd> 
<dt>$dlink-&gt;<b>stp_i_root_port()</b></dt> 
<dd>Returns the STP root port.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$dlink-&gt;<b>interfaces()</b>;</dt> 
<dd>Returns the map between SNMP Interface Identifier (iid) and &quot;ifName&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
