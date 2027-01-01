---
title: "SNMP::Info::Layer3::NetSNMP(3)"
name: "snmp-info-layer3-netsnmp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-netsnmp/"
description: "SNMP::Info::Layer3::NetSNMP – SNMP Interface to L3 Net-SNMP Devices"
---

<p>SNMP::Info::Layer3::NetSNMP – SNMP Interface to L3 Net-SNMP Devices</p> <h2>AUTHORS</h2>
<p>Bradley Baetz and Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $netsnmp = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $netsnmp-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Generic Net-SNMP devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>UCD-SNMP-MIB</i></dt> 
 
<dt><i>NET-SNMP-TC</i></dt> 
 
<dt><i>HOST-RESOURCES-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$netsnmp-&gt;<b>vendor()</b></dt> 
<dd>Returns 'Net-SNMP'.</dd> 
<dt>$netsnmp-&gt;<b>os()</b></dt> 
<dd>Returns the OS extracted from &quot;sysDescr&quot;.</dd> 
<dt>$netsnmp-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;, along with the Net-SNMP version.</dd> 
<dt>$netsnmp-&gt;<b>uptime()</b></dt> 
<dd>Returns the system uptime instead of the agent uptime. NOTE: discontinuity timers and other Time Stamp based objects are based on agent uptime, so use <b>orig_uptime()</b>.</dd> 
<dt>$netsnmp-&gt;<b>serial()</b></dt> 
<dd>Returns ''.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$netsnmp-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores loopback</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>NOTES</h2>
<p>In order to cause SNMP::Info to classify your device into this class, it may be necessary to put a configuration line into your <i>snmpd.conf</i> similar to</p>

<pre>  sysobjectid .1.3.6.1.4.1.8072.3.2.N
</pre>
<p>where N is the object ID for your OS from the &quot;NET-SNMP-TC&quot; MIB (or 255 if not listed). Some Net-SNMP installations default to an incorrect return value for &quot;system.sysObjectId&quot;.</p>
<p>In order to recognize a Net-SNMP device as Layer3, it may be necessary to put a configuration line similar to</p>

<pre>  sysservices 76
</pre>
<p>in your <i>snmpd.conf</i>.</p>
