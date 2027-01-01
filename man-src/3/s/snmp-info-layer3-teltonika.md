---
title: "SNMP::Info::Layer3::Teltonika(3)"
name: "snmp-info-layer3-teltonika"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-teltonika/"
description: "SNMP::Info::Layer3::Teltonika – SNMP Interface to Teltonika devices"
---

<p>SNMP::Info::Layer3::Teltonika – SNMP Interface to Teltonika devices</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen initial version based on SNMP::Info::Layer3::PacketFront</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $info = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $info-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Teltonika devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>UCD-SNMP-MIB</i></dt> 
 
<dt><i>NET-SNMP-TC</i></dt> 
 
<dt><i>HOST-RESOURCES-MIB</i></dt> 
 
<dt><i>TELTONIKA-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$info-&gt;<b>vendor()</b></dt> 
<dd>Returns 'teltonika'.</dd> 
<dt>$info-&gt;<b>os()</b></dt> 
<dd>Returns 'rutos'.</dd> 
<dt>$info-&gt;<b>os_ver()</b></dt> 
<dd>Returns the value of &quot;firmwareVersion&quot;.</dd> 
<dt>$info-&gt;<b>model()</b></dt> 
<dd>Returns the value of &quot;productCode&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
