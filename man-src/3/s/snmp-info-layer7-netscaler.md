---
title: "SNMP::Info::Layer7::Netscaler(3)"
name: "snmp-info-layer7-netscaler"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-netscaler/"
description: "SNMP::Info::Layer7::Netscaler – SNMP Interface to Citrix Netscaler appliances"
---

<p>SNMP::Info::Layer7::Netscaler – SNMP Interface to Citrix Netscaler appliances</p> <h2>AUTHORS</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $ns = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $ns-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Citrix Netscaler appliances</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>NS-ROOT-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer7 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$ns-&gt;<b>vendor()</b></dt> 
<dd>Returns 'citrix'.</dd> 
<dt>$ns-&gt;<b>os()</b></dt> 
<dd>Returns 'netscaler'.</dd> 
<dt>$ns-&gt;<b>os_ver()</b></dt> 
<dd>Release extracted from &quot;sysBuildVersion&quot;.</dd> 
<dt>$ns-&gt;<b>model()</b></dt> 
<dd>Model extracted from &quot;sysHardwareVersionDesc&quot;.</dd> 
<dt>$ns-&gt;<b>cpu()</b></dt> 
<dd>&quot;resCpuUsage&quot;</dd> 
<dt>$ns-&gt;<b>build_ver()</b></dt> 
<dd>&quot;sysBuildVersion&quot;</dd> 
<dt>$ns-&gt;<b>sys_hw_desc()</b></dt> 
<dd>&quot;sysHardwareVersionDesc&quot;</dd> 
<dt>$ns-&gt;<b>serial()</b></dt> 
<dd>&quot;sysHardwareSerialNumber&quot;</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$ns-&gt;<b>ip_index()</b></dt> 
<dd>&quot;ipAddr&quot;</dd> 
<dt>$ns-&gt;<b>ip_netmask()</b></dt> 
<dd>&quot;ipNetmask&quot;</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p>
