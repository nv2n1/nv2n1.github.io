---
title: "SNMP::Info::Layer3::Contivity(3)"
name: "snmp-info-layer3-contivity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-contivity/"
description: "SNMP::Info::Layer3::Contivity – SNMP Interface to Avaya/Nortel VPN Routers (formerly Contivity Extranet Switches)."
---

<p>SNMP::Info::Layer3::Contivity – SNMP Interface to Avaya/Nortel VPN Routers (formerly Contivity Extranet Switches).</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $contivity = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $contivity-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for Avaya/Nortel VPN Routers (formerly Contivity Extranet Switch).</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$contivity-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$contivity-&gt;<b>model()</b></dt> 
<dd>Returns the chassis name. <p>(&quot;entPhysicalModelName.1&quot;)</p> </dd> 
<dt>$contivity-&gt;<b>os()</b></dt> 
<dd>Returns 'contivity'</dd> 
<dt>$contivity-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from (&quot;sysDescr&quot;).</dd> 
<dt>$contivity-&gt;<b>serial()</b></dt> 
<dd>Returns the chassis serial number. <p>(&quot;entPhysicalSerialNum.1&quot;)</p> </dd> 
<dt>$contivity-&gt;<b>mac()</b></dt> 
<dd>Returns the MAC address of the first Ethernet Interface.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$contivity-&gt;<b>layers()</b></dt> 
<dd>Returns 00000100. Contivity does not support bridge MIB, so override reported layers.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$contivity-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port. Skips loopback and tunnel interfaces.</dd> 
<dt>$contivity-&gt;<b>i_name()</b></dt> 
<dd>Interface Name field. Skips loopback and tunnel interfaces.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
