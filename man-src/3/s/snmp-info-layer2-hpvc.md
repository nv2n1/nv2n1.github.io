---
title: "SNMP::Info::Layer2::HPVC(3)"
name: "snmp-info-layer2-hpvc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-hpvc/"
description: "SNMP::Info::Layer2::HPVC – SNMP Interface to HP Virtual Connect Switches"
---

<p>SNMP::Info::Layer2::HPVC – SNMP Interface to HP Virtual Connect Switches</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $hp = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $hp-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a HP Virtual Connect Switch via SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>HPVC-MIB</i></dt> 
 
<dt><i>CPQSINFO-MIB</i></dt> 
 
<dt><i>HPVCMODULE-MIB</i></dt> 

</dl>
<p>All required MIBs can be found in the netdisco-mibs package.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$hp-&gt;<b>os()</b></dt> 
<dd>Returns 'hpvc'</dd> 
<dt>$hp-&gt;<b>os_bin()</b></dt> 
<dd>&quot;cpqHoFwVerVersion.1&quot;</dd> 
<dt>$hp-&gt;<b>os_ver()</b></dt> 
<dd>&quot;cpqHoSWRunningVersion.1&quot;</dd> 
<dt>$hp-&gt;<b>serial()</b></dt> 
<dd>&quot;cpqSiSysSerialNum.0&quot;</dd> 
<dt>$hp-&gt;<b>vendor()</b></dt> 
<dd>hp</dd> 
<dt>$hp-&gt;<b>model()</b></dt> 
<dd>&quot;cpqSiProductName.0&quot;</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
