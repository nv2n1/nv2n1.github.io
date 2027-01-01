---
title: "SNMP::Info::Layer2(3)"
name: "snmp-info-layer2"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2/"
description: "SNMP::Info::Layer2 – SNMP Interface to network devices serving Layer2 only."
---

<p>SNMP::Info::Layer2 – SNMP Interface to network devices serving Layer2 only.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $l2 = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $l2-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";
 # Let's get some basic Port information
 my $interfaces = $l2-&gt;interfaces();
 my $i_up       = $l2-&gt;i_up();
 my $i_speed    = $l2-&gt;i_speed();
 foreach my $iid (keys %$interfaces) {
    my $port  = $interfaces-&gt;{$iid};
    my $up    = $i_up-&gt;{$iid};
    my $speed = $i_speed-&gt;{$iid}
    print "Port $port is $up. Port runs at $speed.\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This class is usually used as a superclass for more specific device classes listed under SNMP::Info::Layer2::* Please read all docs under SNMP::Info first.</p>
<p>Provides abstraction to the configuration information obtainable from a Layer2 device through SNMP. Information is stored in a number of MIBs.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $l2 = new SNMP::Info::Layer2(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info</dt> 
 
<dt>SNMP::Info::Bridge</dt> 
 
<dt>SNMP::Info::DocsisHE</dt> 
 
<dt>SNMP::Info::Entity</dt> 
 
<dt>SNMP::Info::LLDP</dt> 
 
<dt>SNMP::Info::PowerEthernet</dt> 
 
<dt>SNMP::Info::PortAccessEntity</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes</dt> 
<dd>MIBs required by the inherited classes listed above.</dd>
</dl>
<p>MIBs can be found in netdisco-mibs package.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p> <h3>Overrides</h3>
<dl> 
<dt>$l2-&gt;<b>model()</b></dt> 
<dd>Cross references $l2-&gt;<b>id()</b> with product IDs in the Cisco MIBs. <p>For HP devices, removes 'hpswitch' from the name</p> <p>For Cisco devices, removes c&lt;'sysid'&gt; from the name</p> </dd> 
<dt>$l2-&gt;<b>vendor()</b></dt> 
<dd>Tries to discover the vendor from $l2-&gt;<b>model()</b> and $l2-&gt;<b>description()</b></dd> 
<dt>$l2-&gt;<b>serial()</b></dt> 
<dd>Returns a serial number if found from <i>ENTITY-MIB</i> and <i>OLD-CISCO-</i>... MIB.</dd>
</dl> <h3>Globals imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p> <h3>Globals imported from SNMP::Info::Bridge</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Bridge for details.</p> <h3>Globals imported from SNMP::Info::Entity</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Entity for details.</p> <h3>Globals imported from SNMP::Info::LLDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::LLDP for details.</p> <h3>Globals imported from SNMP::Info::PortAccessEntity</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::PortAccessEntity for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$l2-&gt;<b>interfaces()</b></dt> 
<dd>Creates a map between the interface identifier (iid) and the physical port name. <p>Defaults to &quot;ifDescr&quot; but checks and overrides with &quot;ifName&quot;</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p> <h3>Table Methods imported from SNMP::Info::Bridge</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Bridge for details.</p> <h3>Table Methods imported from SNMP::Info::Entity</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Entity for details.</p> <h3>Table Methods imported from SNMP::Info::LLDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::LLDP for details.</p> <h3>Table Methods imported from SNMP::Info::PortAccessEntity</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::PortAccessEntity for details.</p>
