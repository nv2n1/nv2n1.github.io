---
title: "SNMP::Info::Layer3::Lenovo(3)"
name: "snmp-info-layer3-lenovo"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-lenovo/"
description: "SNMP::Info::Layer3::Lenovo – SNMP Interface to Lenovo switches running CNOS."
---

<p>SNMP::Info::Layer3::Lenovo – SNMP Interface to Lenovo switches running CNOS.</p> <h2>AUTHORS</h2>
<p>Nick Nauwelaerts</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 use SNMP::Info;
 my $cnos = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $cnos-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Lenovo switches running CNOS.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::IEEE802dot3ad</dt> 
 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>LENOVO-ENV-MIB</i></dt> 
 
<dt><i>LENOVO-PRODUCTS-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See SNMP::Info::IEEE802dot3ad for its own MIB requirements.</p>
<p>See SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP.</p>
<dl> 
<dt>$cnos-&gt;<b>mac()</b></dt> 
<dd>Returns base mac based on &quot;dot1dBaseBridgeAddress&quot;.</dd> 
<dt>$cnos-&gt;<b>os_ver()</b></dt> 
<dd>Returns the OS version extracted from &quot;entPhysicalSoftwareRev.1&quot;.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$cnos-&gt;<b>vendor()</b></dt> 
<dd>Returns 'lenovo'.</dd> 
<dt>$cnos-&gt;<b>os()</b></dt> 
<dd>Returns 'cnos'.</dd>
</dl> <h3>Globals imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$cnos-&gt;<b>agg_ports_cnos()</b></dt> 
<dd>placeholder function, will return agg_ports mapping once implemented.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$cnos-&gt;<b>i_description()</b></dt> 
<dd>Uses &quot;ifName&quot; to match most other devices.</dd> 
<dt>$cnos-&gt;<b>i_name()</b></dt> 
<dd>Uses &quot;ifDescr&quot; to match most other devices.</dd> 
<dt>$cnos-&gt;<b>i_speed()</b></dt> 
<dd>CNOS does not set &quot;ifSpeed&quot; to 4294967295 for high speed links, return orig_if_speed_high() instead. SNMP::Info will handle this correctly.</dd> 
<dt>$cnos-&gt;<b>i_speed_raw()</b></dt> 
<dd>If &quot;ifSpeedHigh&quot; &gt; 2500 we overwrite i_speed_raw(), using the formula: &quot;ifSpeedHigh&quot; * 1_000_000.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p>
