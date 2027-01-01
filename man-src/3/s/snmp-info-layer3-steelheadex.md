---
title: "SNMP::Info::Layer3::SteelheadEx(3)"
name: "snmp-info-layer3-steelheadex"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-steelheadex/"
description: "SNMP::Info::Layer3::SteelheadEx – SNMP Interface to Riverbed Steelhead WAN optimization appliances."
---

<p>SNMP::Info::Layer3::SteelheadEx – SNMP Interface to Riverbed Steelhead WAN optimization appliances.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $riverbed = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $riverbed-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Riverbed Steelhead WAN optimization appliances.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<p><i>STEELHEAD-MIB</i></p>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$riverbed-&gt;<b>vendor()</b></dt> 
<dd>Returns 'riverbed'</dd> 
<dt>$riverbed-&gt;<b>model()</b></dt> 
<dd>Returns the chassis model. <p>(&quot;STEELHEAD-MIB::model&quot;)</p> </dd> 
<dt>$riverbed-&gt;<b>os()</b></dt> 
<dd>Returns 'steelhead'</dd> 
<dt>$riverbed-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from (&quot;systemVersion&quot;).</dd> 
<dt>$riverbed-&gt;<b>serial()</b></dt> 
<dd>Returns the chassis serial number. <p>(&quot;serialNumber&quot;)</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$riverbed-&gt;<b>layers()</b></dt> 
<dd>Returns 01001100. Steelhead does not support bridge MIB, so override reported layers.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
