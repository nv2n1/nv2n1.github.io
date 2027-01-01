---
title: "SNMP::Info::Layer7::APC(3)"
name: "snmp-info-layer7-apc"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-apc/"
description: "SNMP::Info::Layer7::APC – SNMP Interface to APC UPS devices"
---

<p>SNMP::Info::Layer7::APC – SNMP Interface to APC UPS devices</p> <h2>AUTHOR</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $apc = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $apc-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a APC UPS via SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>POWERNET-MIB</i></dt> 

</dl>
<p>All required MIBs can be found in the netdisco-mibs package.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$apc-&gt;<b>os()</b></dt> 
<dd>Returns 'aos'</dd> 
<dt>$apc-&gt;<b>os_bin()</b></dt> 
<dd>&quot;POWERNET-MIB::experimental.2.4.1.4.2&quot;</dd> 
<dt>$apc-&gt;<b>os_ver()</b></dt> 
<dd>&quot;POWERNET-MIB::experimental.2.4.1.4.1&quot;</dd> 
<dt>$apc-&gt;<b>serial()</b></dt> 
<dd>Combines the UPS serial &quot;upsAdvIdentSerialNumber.0&quot; with the management card serial &quot;POWERNET-MIB::experimental.2.4.1.2.1&quot; into a pretty string.</dd> 
<dt>$apc-&gt;<b>vendor()</b></dt> 
<dd>Returns 'apc'</dd> 
<dt>$apc-&gt;<b>model()</b></dt> 
<dd>&quot;upsBasicIdentModel.0&quot;</dd> 
<dt>$apc-&gt;<b>ps1_type()</b></dt> 
<dd>Returns 'UPS status'</dd> 
<dt>$apc-&gt;<b>ps1_status()</b></dt> 
<dd>Returns the main UPS status from &quot;upsBasicOutputStatus.0&quot;</dd> 
<dt>$apc-&gt;<b>ps2_type()</b></dt> 
<dd>Returns 'Battery status'</dd> 
<dt>$apc-&gt;<b>ps2_status()</b></dt> 
<dd>Returns the battery status from &quot;upsBasicBatteryStatus.0&quot;</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer7 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer7 for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
