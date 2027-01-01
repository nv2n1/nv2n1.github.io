---
title: "SNMP::Info::Layer7::CiscoIPS(3)"
name: "snmp-info-layer7-ciscoips"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-ciscoips/"
description: "SNMP::Info::Layer7::CiscoIPS – Cisco Adaptive Security Appliance IPS module"
---

<p>SNMP::Info::Layer7::CiscoIPS – Cisco Adaptive Security Appliance IPS module</p> <h2>AUTHOR</h2>
<p>Moe Kraus</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $info = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myIPS',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $info-&gt;class();
 print "SNMP::Info determined this device to fall under subclass: $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Cisco IPS Module</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Entity</dt> 
 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See classes listed above for their required MIBs.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$info-&gt;<b>b_mac()</b></dt> 
<dd>Returns base mac. Matches only on e4:d3:f1</dd> 
<dt>$info-&gt;<b>serial()</b></dt> 
<dd>Fetches serial from Module</dd> 
<dt>$info-&gt;<b>e_index()</b></dt> 
<dd>overrides Entity-&gt;<b>e_index()</b> since entity table the IPS delivering is buggy.</dd> 
<dt>$info-&gt;layers</dt> 
<dd>Returns '01001000'</dd> 
<dt>$info-&gt;model</dt> 
<dd>Returns model name</dd> 
<dt>$info-&gt;productname</dt> 
<dd>Returns the product name</dd> 
<dt>$info-&gt;serial</dt> 
<dd>Returns the serial number</dd> 
<dt>$info-&gt;sysdescr</dt> 
<dd>Returns the system description</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer7 for details.</p> <h3>Global Methods imported from SNMP::Info::Entity</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Entity for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer7 for details.</p> <h3>Table Methods imported from SNMP::Info::Entity</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Entity for details.</p>
