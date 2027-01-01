---
title: "SNMP::Info::Layer3::Scalance(3)"
name: "snmp-info-layer3-scalance"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-scalance/"
description: "SNMP::Info::Layer3::Scalance – SNMP Interface to Siemens Scalance Switches"
---

<p>SNMP::Info::Layer3::Scalance – SNMP Interface to Siemens Scalance Switches</p> <h2>AUTHOR</h2>
<p>Christoph Handel</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $scalance = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $scalance-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Siemens Scalance Switch via SNMP.</p>
<p>Tested only with scalance xr524</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>AUTOMATION-SMI</i></dt> 
 
<dt><i>AUTOMATION-SYSTEM-MIB</i></dt> 
 
<dt><i>AUTOMATION-TC</i></dt> 
 
<dt><i>SIEMENS-SMI</i></dt> 
 
<dt><i>SN-MSPS-SCX-MIB</i></dt> 

</dl>
<p>&lt;https://support.industry.siemens.com/cs/document/22015045/private-mibs%3A-scalance-x-scalance-w-and-snmp-opc-profile?dti=0&amp;lc=en-DE&gt;</p>
<p>&lt;https://support.industry.siemens.com/cs/document/67637278/automationmib-now-available-for-download-in-version-v02-00-00-02-?dti=0&amp;lc=en-TN&gt;</p>  <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$scalance-&gt;<b>layers()</b></dt> 
<dd>Overwrite snmp value, we support 1-3</dd> 
<dt>$scalance-&gt;<b>os()</b></dt> 
<dd>Returns scalance</dd> 
<dt>$scalance-&gt;<b>vendor()</b></dt> 
<dd>Returns siemens</dd> 
<dt>$scalance-&gt;<b>model()</b></dt> 
<dd>extract a meaningful name from description</dd> 
<dt>$scalance-&gt;<b>mac()</b></dt> 
<dd>use the dot1dBaseBridgeAddress</dd> 
<dt>$scalance-&gt;<b>os_ver()</b></dt> 
<dd>clean up os_version string</dd> 
<dt>$scalance-&gt;<b>i_description()</b></dt> 
<dd>siemens returns a description including firmware, switch serial, etc clean it up. Try to use anything past VLAN or Port. And if this fails past the last comma</dd> 
<dt>$scalance-&gt;<b>lldp_ip()</b></dt> 
<dd>simatic does not implement lldpRemManAddrIfSubtype but remote system names are available try to resolve them via DNS and use that</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$scalance-&gt;<b>lldp_ip()</b></dt> 
<dd>Returns reference to hash of ports to remote ips. <p>simatic does not implement lldpRemManAddrIfSubtype but remote system names are available try to resolve them via DNS and use that.</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p>
