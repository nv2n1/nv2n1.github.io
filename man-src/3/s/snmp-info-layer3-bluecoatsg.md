---
title: "SNMP::Info::Layer3::BlueCoatSG(3)"
name: "snmp-info-layer3-bluecoatsg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-bluecoatsg/"
description: "SNMP::Info::Layer3::BlueCoatSG – SNMP Interface to Blue Coat SG Series proxy devices"
---

<p>SNMP::Info::Layer3::BlueCoatSG – SNMP Interface to Blue Coat SG Series proxy devices</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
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
<p>Subclass for Blue Coat SG Series proxy devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>BLUECOAT-SG-PROXY-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$router-&gt;<b>vendor()</b></dt> 
<dd>Returns 'bluecoat'</dd> 
<dt>$router-&gt;<b>os()</b></dt> 
<dd>Returns 'sgos'</dd> 
<dt>$router-&gt;<b>os_ver()</b></dt> 
<dd>Tries to resolve version string from &quot;sgProxyVersion&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
