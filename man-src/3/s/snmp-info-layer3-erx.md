---
title: "SNMP::Info::Layer3::ERX(3)"
name: "snmp-info-layer3-erx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-erx/"
description: "SNMP::Info::Layer3::ERX – SNMP Interface to Juniper ERX Layer 3 routers."
---

<p>SNMP::Info::Layer3::ERX – SNMP Interface to Juniper ERX Layer 3 routers.</p> <h2>AUTHORS</h2>
<p>Rob Woodward</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ERX = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $ERX-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Juniper ERX switches</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ERX-&gt;<b>vendor()</b></dt> 
<dd>Returns 'juniper'.</dd> 
<dt>$ERX-&gt;<b>os()</b></dt> 
<dd>Returns 'JunOSe'.</dd> 
<dt>$ERX-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$ERX-&gt;<b>model()</b></dt> 
<dd>Returns the hardware model extracted from &quot;sysDescr&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$ERX-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores InLoopback and Console interfaces</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
