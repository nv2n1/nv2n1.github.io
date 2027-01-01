---
title: "SNMP::Info::Layer3::Fortinet(3)"
name: "snmp-info-layer3-fortinet"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-fortinet/"
description: "SNMP::Info::Layer3::Fortinet – SNMP Interface to Fortinet network devices."
---

<p>SNMP::Info::Layer3::Fortinet – SNMP Interface to Fortinet network devices.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $fortinet = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $fortinet-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Fortinet network devices.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::Aggregate</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>FORTINET-CORE-MIB</i></dt> 
 
<dt><i>FORTINET-FORTIAUTHENTICATOR-MIB</i></dt> 
 
<dt><i>FORTINET-FORTIMANAGER-FORTIANALYZER-MIB</i></dt> 
 
<dt><i>FORTINET-FORTIGATE-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::Aggregate for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$fortinet-&gt;<b>vendor()</b></dt> 
<dd>Returns 'fortinet'</dd> 
<dt>$fortinet-&gt;<b>model()</b></dt> 
<dd>Returns the chassis model.</dd> 
<dt>$fortinet-&gt;<b>os()</b></dt> 
<dd>Returns 'fortios'</dd> 
<dt>$fortinet-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from the Fortinet MIB in this order: <p>(&quot;fgSysVersion&quot;) (&quot;fmSysVersion&quot;) (&quot;facSysVersion&quot;)</p> </dd> 
<dt>$fortinet-&gt;<b>serial()</b></dt> 
<dd>Returns the chassis serial number. <p>(&quot;fnSysSerial&quot;)</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$fortinet-&gt;<b>interfaces()</b>;</dt> 
<dd>Returns the map between SNMP Interface Identifier (iid) and &quot;ifName&quot;.</dd> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
