---
title: "SNMP::Info::Layer2::3Com(3)"
name: "snmp-info-layer2-3com"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-3com/"
description: "SNMP::Info::Layer2::3Com – SNMP Interface to L2 3Com Switches"
---

<p>SNMP::Info::Layer2::3Com – SNMP Interface to L2 3Com Switches</p> <h2>AUTHOR</h2>
<p>Max Kosmach</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $router = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $router-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for 3Com L2 devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>A3Com-products-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$device-&gt;<b>vendor()</b></dt> 
<dd>Returns '3com'</dd> 
<dt>$device-&gt;<b>os()</b></dt> 
<dd>Returns '3Com'</dd> 
<dt>$device-&gt;<b>os_ver()</b></dt> 
<dd>Return os version</dd> 
<dt>$device-&gt;<b>model()</b></dt> 
<dd>Returns device model extracted from description</dd> 
<dt>$device-&gt;<b>serial()</b></dt> 
<dd>Returns serial number</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
