---
title: "SNMP::Info::Layer2::Exinda(3)"
name: "snmp-info-layer2-exinda"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-exinda/"
description: "SNMP::Info::Layer2::Exinda – SNMP Interface to exinda / gfi traffic shapers."
---

<p>SNMP::Info::Layer2::Exinda – SNMP Interface to exinda / gfi traffic shapers.</p> <h2>AUTHORS</h2>
<p>nick nauwelaerts</p> <h2>SYNOPSIS</h2>
<pre><code>    # Let SNMP::Info determine the correct subclass for you.
    my $exinda = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class      = $exinda-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for exinda / gfi network orchestrator traffic shapers.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>EXINDA-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$exinda-&gt;<b>layers()</b></dt> 
<dd>Returns '01001110'.</dd> 
<dt>$exinda-&gt;<b>mac()</b></dt> 
<dd>Returns a mac address extracted from &quot;systemHostId&quot;.</dd> 
<dt>$exinda-&gt;<b>model()</b></dt> 
<dd>Returns &quot;hardwareSeries&quot;.</dd> 
<dt>$exinda-&gt;<b>os()</b></dt> 
<dd>Returns 'exos'.</dd> 
<dt>$exinda-&gt;<b>os_ver()</b></dt> 
<dd>Returns &quot;systemVersion&quot;.</dd> 
<dt>$exinda-&gt;<b>uptime()</b></dt> 
<dd>Returns the uptime extracted from &quot;systemUptime&quot;.</dd> 
<dt>$exinda-&gt;<b>vendor()</b></dt> 
<dd>Returns 'exinda'.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
