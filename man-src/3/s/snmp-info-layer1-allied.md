---
title: "SNMP::Info::Layer1::Allied(3)"
name: "snmp-info-layer1-allied"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer1-allied/"
description: "SNMP::Info::Layer1::Allied – SNMP Interface to old Allied Hubs"
---

<p>SNMP::Info::Layer1::Allied – SNMP Interface to old Allied Hubs</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $allied = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhub',
                          Community   =&gt; 'public',
                          Version     =&gt; 1
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $allied-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Allied device through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer1</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ATI-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer1 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$allied-&gt;<b>vendor()</b></dt> 
<dd>Returns 'allied' :)</dd> 
<dt>$allied-&gt;<b>os()</b></dt> 
<dd>Returns 'allied'</dd> 
<dt>$allied-&gt;<b>os_ver()</b></dt> 
<dd>Culls Version from <b>description()</b></dd> 
<dt>$allied-&gt;<b>root_ip()</b></dt> 
<dd>Returns IP Address of Managed Hub. <p>(&quot;actualIpAddr&quot;)</p> </dd> 
<dt>$allied-&gt;<b>model()</b></dt> 
<dd>Tries to cull out &quot;AT-nnnnX&quot; out of the description field.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer1</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer1 for details.</p> <h2>TABLE METHODS</h2> <h3>Overrides</h3>
<dl> 
<dt>$allied-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to map of IIDs to human-set port name.</dd> 
<dt>$allied-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status. Changes the values of <b>ati_up()</b> to 'up' and 'down'.</dd>
</dl> <h3>Allied MIB</h3>
<dl> 
<dt>$allied-&gt;<b>ati_p_name()</b></dt> 
<dd>(&quot;portName&quot;)</dd> 
<dt>$allied-&gt;<b>ati_up()</b></dt> 
<dd>(&quot;linkTestLED&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer1</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer1 for details.</p>
