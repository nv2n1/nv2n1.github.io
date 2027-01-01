---
title: "SNMP::Info::Layer3::PacketFront(3)"
name: "snmp-info-layer3-packetfront"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-packetfront/"
description: "SNMP::Info::Layer3::PacketFront – SNMP Interface to PacketFront devices"
---

<p>SNMP::Info::Layer3::PacketFront – SNMP Interface to PacketFront devices</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen initial version based on SNMP::Info::Layer3::NetSNMP by Bradley Baetz and Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $pfront = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $pfront-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for PacketFront devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>UCD-SNMP-MIB</i></dt> 
 
<dt><i>NET-SNMP-TC</i></dt> 
 
<dt><i>HOST-RESOURCES-MIB</i></dt> 
 
<dt><i>PACKETFRONT-PRODUCTS-MIB</i></dt> 
 
<dt><i>PACKETFRONT-DRG-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$pfront-&gt;<b>vendor()</b></dt> 
<dd>Returns 'packetfront'.</dd> 
<dt>$pfront-&gt;<b>os()</b></dt> 
<dd>Returns the OS extracted from &quot;sysDescr&quot;.</dd> 
<dt>$pfront-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$pfront-&gt;<b>serial()</b></dt> 
<dd>Returns the value of &quot;productSerialNo&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$pfront-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores loopback</p> </dd> 
<dt>$pfront-&gt;<b>layers()</b></dt> 
<dd>L2 capability isn't always reported correctly by the device itself; what the device reports is augmented with L2 capability if the device has bridge ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
