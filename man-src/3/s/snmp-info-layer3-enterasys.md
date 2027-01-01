---
title: "SNMP::Info::Layer3::Enterasys(3)"
name: "snmp-info-layer3-enterasys"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-enterasys/"
description: "SNMP::Info::Layer3::Enterasys – SNMP Interface to Enterasys Network Devices"
---

<p>SNMP::Info::Layer3::Enterasys – SNMP Interface to Enterasys Network Devices</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $enterasys = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $enterasys-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Enterasys device through SNMP.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::MAU</dt> 
 
<dt>SNMP::Info::CDP</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ENTERASYS-OIDS-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::CDP for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$enterasys-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $enterasys-&gt;<b>id()</b> against the <i>ENTERASYS-OIDS-MIB</i>.</dd> 
<dt>$enterasys-&gt;<b>vendor()</b></dt> 
<dd>Returns enterasys</dd> 
<dt>$enterasys-&gt;<b>os()</b></dt> 
<dd>Returns enterasys</dd> 
<dt>$enterasys-&gt;<b>os_ver()</b></dt> 
<dd>Returns os version extracted from &quot;sysDescr&quot;</dd> 
<dt>$enterasys-&gt;<b>mac()</b></dt> 
<dd>Returns base mac <p>(&quot;dot1dBaseBridgeAddress&quot;)</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h3>Globals imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::CDP for details.</p> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$enterasys-&gt;<b>interfaces()</b></dt> 
<dd>Mapping between the Interface Table Index (iid) and the physical port name.</dd> 
<dt>$enterasys-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Creates a key for each IID that should be ignored. <p>Currently looks for rs232, tunnel,loopback,lo,null from $enterasys-&gt;<b>interfaces()</b></p> </dd> 
<dt>$enterasys-&gt;<b>i_duplex()</b></dt> 
<dd>See documentation for <b>mau_i_duplex()</b> in &quot;TABLE METHODS&quot; in SNMP::Info::MAU.</dd> 
<dt>$enterasys-&gt;<b>i_duplex_admin()</b></dt> 
<dd>See documentation for <b>mau_i_duplex_admin()</b> in &quot;TABLE METHODS&quot; in SNMP::Info::MAU.</dd>
</dl> <h3>Time Filter Table Index Overrides</h3>
<p>The time filter &quot;TimeFilter&quot; implementation continuously increments when walked and we may never reach the end of the table. This behavior can be modified with the &quot;set snmp timefilter break disable&quot; command, unfortunately it is not the default. These methods are overridden to supply a partial value of zero which means no time filter.</p>
<dl> 
<dt>$enterasys-&gt;<b>qb_fdb_index()</b></dt> 
 
<dt>$enterasys-&gt;<b>i_vlan_membership()</b></dt> 
 
<dt>$enterasys-&gt;<b>i_vlan_membership_untagged()</b></dt> 
 
<dt>$enterasys-&gt;<b>lldp_if()</b></dt> 
 
<dt>$enterasys-&gt;<b>lldp_ip()</b></dt> 
 
<dt>$enterasys-&gt;<b>lldp_port()</b></dt> 
 
<dt>$enterasys-&gt;<b>lldp_id()</b></dt> 
 
<dt>$enterasys-&gt;<b>lldp_platform()</b></dt> 

</dl> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p> <h3>Table Methods imported from SNMP::Info::CDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::CDP for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
