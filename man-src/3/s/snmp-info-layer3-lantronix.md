---
title: "SNMP::Info::Layer3::Lantronix(3)"
name: "snmp-info-layer3-lantronix"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-lantronix/"
description: "SNMP::Info::Layer3::Lantronix – SNMP Interface to Lantronix devices such as terminal servers"
---

<p>SNMP::Info::Layer3::Lantronix – SNMP Interface to Lantronix devices such as terminal servers</p> <h2>AUTHOR</h2>
<p>J R Binks</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $device = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'mydevice',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $device-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Lantronix devices such as terminal servers.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>LANTRONIX-MIB</i></dt> 
 
<dt><i>LANTRONIX-SLC-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$device-&gt;<b>vendor()</b></dt> 
<dd>Returns 'lantronix'.</dd> 
<dt>$device-&gt;<b>os()</b></dt> 
<dd>Returns 'EvolutionOS' for EDS devices, else returns 'LantronixOS'.</dd> 
<dt>$device-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version.</dd> 
<dt>$device-&gt;<b>model()</b></dt> 
<dd>Returns the model.</dd> 
<dt>$device-&gt;<b>serial()</b></dt> 
<dd>Returns the serial number.</dd> 
<dt>$device-&gt;<b>ps1_status()</b></dt> 
<dd>Power supply 1 status</dd> 
<dt>$device-&gt;<b>ps2_status()</b></dt> 
<dd>Power supply 2 status</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Lantronix specific items</h3>
<p>None at present.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
