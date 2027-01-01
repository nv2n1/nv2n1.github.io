---
title: "SNMP::Info::Layer3::Mikrotik(3)"
name: "snmp-info-layer3-mikrotik"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-mikrotik/"
description: "SNMP::Info::Layer3::Mikrotik – SNMP Interface to Mikrotik devices"
---

<p>SNMP::Info::Layer3::Mikrotik – SNMP Interface to Mikrotik devices</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen initial version based on SNMP::Info::Layer3::NetSNMP by Bradley Baetz and Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $mikrotik = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $mikrotik-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Mikrotik devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>HOST-RESOURCES-MIB</i></dt> 
 
<dt><i>MIKROTIK-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$mikrotik-&gt;<b>vendor()</b></dt> 
<dd>Returns 'mikrotik'.</dd> 
<dt>$mikrotik-&gt;<b>os()</b></dt> 
<dd>Returns 'routeros'.</dd> 
<dt>$mikrotik-&gt;<b>model()</b></dt> 
<dd>Tries to extract the device model from &quot;sysDescr&quot;.</dd> 
<dt>$mikrotik-&gt;<b>os_ver()</b></dt> 
<dd>Returns the value of &quot;mtxrLicVersion&quot;.</dd> 
<dt>$mikrotik-&gt;<b>os_level()</b></dt> 
<dd>Returns the value of RouterOS level &quot;mtxrLicLevel&quot;</dd> 
<dt>$mikrotik-&gt;<b>board_temp()</b></dt> 
 
<dt>$mikrotik-&gt;<b>cpu_temp()</b></dt> 
<dd>Returns the appropriate temperature values</dd> 
<dt>$mikrotik-&gt;<b>serial()</b></dt> 
<dd>Returns the device serial.</dd> 
<dt>$mikrotik-&gt;<b>firmware()</b></dt> 
<dd>Returns the firmware version of hardware.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<p>None.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
