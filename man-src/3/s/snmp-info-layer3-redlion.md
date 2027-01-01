---
title: "SNMP::Info::Layer3::Redlion(3)"
name: "snmp-info-layer3-redlion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-redlion/"
description: "SNMP::Info::Layer3::Redlion – SNMP Interface to redlion routers"
---

<p>SNMP::Info::Layer3::Redlion – SNMP Interface to redlion routers</p> <h2>AUTHORS</h2>
<p>nick nauwelaerts</p> <h2>SYNOPSIS</h2>
<pre><code>    # Let SNMP::Info determine the correct subclass for you.
    my $redlion = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class      = $redlion-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for redlion routers.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>RED-LION-RAM-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$redlion-&gt;<b>layers()</b></dt> 
<dd>Returns '00000110' since sysServices returns undef.</dd> 
<dt>$redlion-&gt;<b>model()</b></dt> 
<dd>Returns the model extracted from &quot;unitDescription&quot;.</dd> 
<dt>$redlion-&gt;<b>os()</b></dt> 
<dd>Returns 'sn'.</dd> 
<dt>$redlion-&gt;<b>os_ver()</b></dt> 
<dd>Returns the os version extracted from &quot;unitFirmwareVersion&quot;.</dd> 
<dt>$redlion-&gt;<b>serial()</b></dt> 
<dd>Returns the serial extracted from &quot;unitSerialNumber&quot;. Must be enabled in the snmp setup of the device to show this.</dd> 
<dt>$redlion-&gt;<b>vendor()</b></dt> 
<dd>Returns 'redlion'.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
