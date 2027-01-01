---
title: "SNMP::Info::Layer3::CheckPoint(3)"
name: "snmp-info-layer3-checkpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-checkpoint/"
description: "SNMP::Info::Layer3::CheckPoint – SNMP Interface to CheckPoint Devices"
---

<p>SNMP::Info::Layer3::CheckPoint – SNMP Interface to CheckPoint Devices</p> <h2>AUTHORS</h2>
<p>Ambroise Rosset</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ckp = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $ckp-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for CheckPoint Devices.</p> <h3>WARNING</h3>
<p>To correctly and completely work on IPSO based devices, you should add the following line in the file &quot;/etc/snmp/snmpd.local.conf&quot; on each of your CheckPoint devices:</p>

<pre> # Netdisco SNMP configuration
 extend  ckpVersion /opt/CPsuite-R77/fw1/bin/fw ver
 extend  ckpAsset /bin/clish -c 'show asset all'
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CHECKPOINT-MIB</i></dt> 
 
<dt><i>UCD-SNMP-MIB</i></dt> 
 
<dt><i>NET-SNMP-EXTEND-MIB</i></dt> 
 
<dt><i>NET-SNMP-TC</i></dt> 
 
<dt><i>HOST-RESOURCES-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ckp-&gt;<b>vendor()</b></dt> 
<dd>Returns &quot;svnApplianceManufacturer&quot; in lowercase, else 'checkpoint'.</dd> 
<dt>$ckp-&gt;<b>model()</b></dt> 
<dd>Returns &quot;svnApplianceProductName&quot;, else the model type based on the sysObjectOID translation.</dd> 
<dt>$ckp-&gt;<b>os()</b></dt> 
<dd>Returns the OS extracted from &quot;sysDescr&quot;.</dd> 
<dt>$ckp-&gt;<b>os_ver()</b></dt> 
<dd>Returns &quot;svnVersion&quot;, else the software version is extracted from &quot;sysDescr&quot;, along with the Net-SNMP version.</dd> 
<dt>$ckp-&gt;<b>uptime()</b></dt> 
<dd>Returns the system uptime instead of the agent uptime. NOTE: discontinuity timers and other Time Stamp based objects are based on agent uptime, so use <b>orig_uptime()</b>.</dd> 
<dt>$ckp-&gt;<b>serial()</b></dt> 
<dd>Returns &lt;svnApplianceSerialNumber&gt;, else the serial number of the device if the SNMP server is configured as indicated previously. Returns '' in other case.</dd> 
<dt>$ckp-&gt;<b>layers()</b></dt> 
<dd>Return '01001100'.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$ckp-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores loopback</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>NOTES</h2>
<p>If your device is not recognized by SNMP::Info as being in the class SNMP::Info::Layer3::CheckPoint you might need additional snmp configuration on the CheckPoint device.</p>
<p>In order to cause SNMP::Info to classify your device into this class, it may be necessary to put a configuration line into your <i>snmpd.conf</i> similar to</p>

<pre>  sysobjectid .1.3.6.1.4.1.8072.3.2.N
</pre>
<p>where N is the object ID for your OS from the &quot;NET-SNMP-TC&quot; MIB (or 255 if not listed). Some Net-SNMP installations default to an incorrect return value for &quot;system.sysObjectId&quot;.</p>
<p>In order to recognize a Net-SNMP device as Layer3, it may be necessary to put a configuration line similar to</p>

<pre>  sysservices 76
</pre>
<p>in your <i>snmpd.conf</i>.</p>
