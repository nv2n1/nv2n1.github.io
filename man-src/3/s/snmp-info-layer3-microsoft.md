---
title: "SNMP::Info::Layer3::Microsoft(3)"
name: "snmp-info-layer3-microsoft"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-microsoft/"
description: "SNMP::Info::Layer3::Microsoft – SNMP Interface to L3 Microsoft Windows routers"
---

<p>SNMP::Info::Layer3::Microsoft – SNMP Interface to L3 Microsoft Windows routers</p> <h2>AUTHOR</h2>
<p>begemot</p> <h2>SYNOPSIS</h2>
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
<p>Subclass for Generic Microsoft Routers running Microsoft Windows OS</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$router-&gt;<b>vendor()</b></dt> 
<dd>Returns 'microsoft'</dd> 
<dt>$router-&gt;<b>os()</b></dt> 
<dd>Returns 'windows'</dd> 
<dt>$router-&gt;<b>os_ver()</b></dt> 
<dd>Returns ''</dd> 
<dt>$router-&gt;<b>model()</b></dt> 
<dd>Returns 'Windows Router'</dd> 
<dt>$router-&gt;<b>serial()</b></dt> 
<dd>Returns ''</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$router-&gt;<b>interfaces()</b></dt> 
<dd>Map the Interfaces to their physical names. Adds interface number to interface name because identical interface cards return identical &quot;ifDescr&quot;.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
