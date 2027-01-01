---
title: "SNMP::Info::Layer2::Allied(3)"
name: "snmp-info-layer2-allied"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-allied/"
description: "SNMP::Info::Layer2::Allied – SNMP Interface to Allied Telesis switches"
---

<p>SNMP::Info::Layer2::Allied – SNMP Interface to Allied Telesis switches</p> <h2>AUTHOR</h2>
<p>Max Baker, Dmitry Sergienko &lt;dmitry@trifle.net&gt;</p> <h2>SYNOPSIS</h2>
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
<dt>SNMP::Info::Layer2</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>AtiSwitch-MIB</i></dt> 
 
<dt><i>AtiStackInfo-MIB</i></dt> 
<dd>Download for your device from ftp://ftp.allied-telesyn.com/pub/switches/mibs/</dd>
</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$allied-&gt;<b>vendor()</b></dt> 
<dd>Returns 'allied'</dd> 
<dt>$allied-&gt;<b>os()</b></dt> 
<dd>Returns 'allied'</dd> 
<dt>$allied-&gt;<b>os_ver()</b></dt> 
<dd>Culls Version from <b>description()</b></dd> 
<dt>$allied-&gt;<b>root_ip()</b></dt> 
<dd>Returns IP Address of Managed Device. <p>(&quot;actualIpAddr&quot;)</p> </dd> 
<dt>$allied-&gt;<b>model()</b></dt> 
<dd>Tries to cull out &quot;AT-nnnnX&quot; out of the description field.</dd> 
<dt>$allied-&gt;<b>mac()</b></dt> 
<dd>Returns device MAC.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h2>TABLE METHODS</h2> <h3>Overrides</h3>
<dl> 
<dt>$allied-&gt;<b>i_up()</b></dt> 
<dd>Returns reference to map of IIDs to link status. Changes the values of <b>ati_up()</b> to 'up' and 'down'.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p>
