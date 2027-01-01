---
title: "SNMP::Info::Layer3::Whiterabbit(3)"
name: "snmp-info-layer3-whiterabbit"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-whiterabbit/"
description: "SNMP::Info::Layer3::Whiterabbit – SNMP Interface to Whiterabbit Switches"
---

<p>SNMP::Info::Layer3::Whiterabbit – SNMP Interface to Whiterabbit Switches</p> <h2>AUTHOR</h2>
<p>Christoph Handel</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $whiterabbit = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $whiterabbit-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Whiterabbit Switch via SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>WR-SWITCH-MIB</i></dt> 
 
<dt><i>WRS-PRODUCTS-MIB</i></dt> 

</dl>
<p>&lt;https://github.com/GSI-CS-CO/wrs_mibs.git&gt;</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$whiterabbit-&gt;<b>layers()</b></dt> 
<dd>Overwrite snmp value, we support 1-3</dd> 
<dt>$whiterabbit-&gt;<b>os()</b></dt> 
<dd>statically returns whiterabbit</dd> 
<dt>$whiterabbit-&gt;<b>vendor()</b></dt> 
<dd>return manufacturer as read from device. e.g. seven solutions, creotech, etc.</dd> 
<dt>$whiterabbit-&gt;<b>model()</b></dt> 
<dd>as returned by mib. no meaningful translation</dd> 
<dt>$whiterabbit-&gt;<b>mac()</b></dt> 
<dd>use the dot1dBaseBridgeAddress</dd> 
<dt>$whiterabbit-&gt;<b>os_ver()</b></dt> 
<dd>including git hash</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p>
