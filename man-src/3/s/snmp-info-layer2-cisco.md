---
title: "SNMP::Info::Layer2::Cisco(3)"
name: "snmp-info-layer2-cisco"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-cisco/"
description: "SNMP::Info::Layer2::Cisco – SNMP Interface to L2 Cisco devices that are not covered in other classes and the base L2 Cisco class for other device specific L2 Cisco classes."
---

<p>SNMP::Info::Layer2::Cisco – SNMP Interface to L2 Cisco devices that are not covered in other classes and the base L2 Cisco class for other device specific L2 Cisco classes.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $cisco = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $cisco-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Generic Layer 2 Cisco devices and the base L2 Cisco class for other device specific L2 Cisco classes.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::CiscoVTP</dt> 
 
<dt>SNMP::Info::CDP</dt> 
 
<dt>SNMP::Info::CiscoStats</dt> 
 
<dt>SNMP::Info::CiscoRTT</dt> 
 
<dt>SNMP::Info::CiscoConfig</dt> 
 
<dt>SNMP::Info::CiscoPortSecurity</dt> 
 
<dt>SNMP::Info::CiscoStpExtensions</dt> 
 
<dt>SNMP::Info::CiscoAgg</dt> 
 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::CiscoVTP for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::CDP for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStats for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoRTT for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoConfig for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoPortSecurity for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoStpExtensions for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::CiscoAgg for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cisco-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cisco'</dd>
</dl> <h3>Global Methods imported from SNMP::Info::CiscoVTP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoVTP for details.</p> <h3>Globals imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CDP for details.</p> <h3>Globals imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Globals imported from SNMP::Info::CiscoRTT</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoRTT for details.</p> <h3>Globals imported from SNMP::Info::CiscoConfig</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoConfig for details.</p> <h3>Globals imported from SNMP::Info::CiscoPortSecurity</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoPortSecurity for details.</p> <h3>Globals imported from SNMP::Info::CiscoStpExtensions</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CiscoStpExtensions for details.</p> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::CiscoVTP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoVTP for details.</p> <h3>Table Methods imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CDP for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStats</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStats for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoRTT</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoRTT for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoConfig</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoConfig for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoPortSecurity</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoPortSecurity for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoStpExtensions</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoStpExtensions for details.</p> <h3>Table Methods imported from SNMP::Info::CiscoAgg</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CiscoAgg for details.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
