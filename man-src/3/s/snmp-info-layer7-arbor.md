---
title: "SNMP::Info::Layer7::Arbor(3)"
name: "snmp-info-layer7-arbor"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-arbor/"
description: "SNMP::Info::Layer7::Arbor – SNMP Interface to Arbor appliances"
---

<p>SNMP::Info::Layer7::Arbor – SNMP Interface to Arbor appliances</p> <h2>AUTHORS</h2>
<p>Rob Woodward</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $Arbor = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $Arbor-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Arbor appliances</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer7 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$Arbor-&gt;<b>vendor()</b></dt> 
<dd>Returns 'arbor'.</dd> 
<dt>$Arbor-&gt;<b>os()</b></dt> 
<dd>Returns 'ArbOS'.</dd> 
<dt>$Arbor-&gt;<b>os_ver()</b></dt> 
<dd>Release extracted from &quot;sysDescr&quot;.</dd> 
<dt>$Arbor-&gt;<b>model()</b></dt> 
<dd>Model extracted from &quot;sysDescr&quot;.</dd> 
<dt>$Arbor-&gt;<b>serial()</b></dt> 
<dd>Returns serial number extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p>
