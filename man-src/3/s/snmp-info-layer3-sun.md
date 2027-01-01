---
title: "SNMP::Info::Layer3::Sun(3)"
name: "snmp-info-layer3-sun"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-sun/"
description: "SNMP::Info::Layer3::Sun – SNMP Interface to L3 Sun Solaris"
---

<p>SNMP::Info::Layer3::Sun – SNMP Interface to L3 Sun Solaris</p> <h2>AUTHOR</h2>
<p>begemot</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $sun = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'mysunrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 1
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $sun-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Generic Sun Routers running SunOS</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$sun-&gt;<b>vendor()</b></dt> 
<dd>Returns 'sun'</dd> 
<dt>$sun-&gt;<b>os()</b></dt> 
<dd>Returns 'sun'</dd> 
<dt>$sun-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from message of the day.</dd> 
<dt>$sun-&gt;<b>model()</b></dt> 
<dd>Returns 'Solaris Router'</dd> 
<dt>$sun-&gt;<b>serial()</b></dt> 
<dd>Returns serial number</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$sun-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores loopback</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
