---
title: "SNMP::Info::Layer2::Netgear(3)"
name: "snmp-info-layer2-netgear"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-netgear/"
description: "SNMP::Info::Layer2::Netgear – SNMP Interface to Netgear switches"
---

<p>SNMP::Info::Layer2::Netgear – SNMP Interface to Netgear switches</p> <h2>AUTHOR</h2>
<pre> Bill Fenner and Zoltan Erszenyi,
 Hacked in LLDP support from Baystack.pm by
 Nic Bernstein &lt;nic@onlight.com&gt;
</pre> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $netgear = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $netgear-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Netgear device through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>MIBs listed in &quot;Required MIBs&quot; in SNMP::Info::Layer2 and its inherited classes.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$netgear-&gt;<b>vendor()</b></dt> 
<dd>Returns 'netgear'</dd> 
<dt>$netgear-&gt;<b>os()</b></dt> 
<dd>Returns 'netgear'</dd> 
<dt>$netgear-&gt;<b>model()</b></dt> 
<dd>Returns concatenation of $e_model and $e_hwver if Entity MIB present, otherwise returns <b>description()</b></dd> 
<dt>$netgear-&gt;<b>os_ver()</b></dt> 
<dd>Returns OS Version.</dd> 
<dt>$netgear-&gt;<b>serial()</b></dt> 
<dd>Returns Serial Number if available (older FS switches have no accessible serial number).</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$netgear-&gt;<b>interfaces()</b></dt> 
<dd>Uses the <b>i_name()</b> field.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
