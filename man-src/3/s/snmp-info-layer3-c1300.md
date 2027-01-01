---
title: "SNMP::Info::Layer3::C1300(3)"
name: "snmp-info-layer3-c1300"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-c1300/"
description: "SNMP::Info::Layer3::C1300 – SNMP Interface to C1300 Networks EOS"
---

<p>SNMP::Info::Layer3::C1300 – SNMP Interface to C1300 Networks EOS</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $C1300 = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $C1300-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for C1300 Networks EOS-based devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Aggregate</dt> 
 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>C1300-PRODUCTS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::Aggregate for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$C1300-&gt;<b>vendor()</b></dt> 
<dd>Returns 'C1300'</dd> 
<dt>$C1300-&gt;<b>model()</b></dt> 
<dd>Tries to reference $C1300-&gt;<b>id()</b> to one of the product MIBs listed above <p>Removes 'C1300' from the name for readability.</p> </dd> 
<dt>$C1300-&gt;<b>os()</b></dt> 
<dd>Returns 'EOS'</dd> 
<dt>$C1300-&gt;<b>os_ver()</b></dt> 
<dd>Grabs the os version from &quot;sysDescr&quot;</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$C1300-&gt;<b>v_name()</b></dt> 
<dd>The VLAN Names.</dd> 
<dt>$C1300-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns info from <i>MAU-MIB</i></dd> 
<dt>$C1300-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns info from <i>MAU-MIB</i></dd> 
<dt>$C1300-&gt;<b>lldp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table.</dd> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt><b>set_i_vlan()</b></dt> 

</dl>
