---
title: "SNMP::Info::Layer3::ArubaCX(3)"
name: "snmp-info-layer3-arubacx"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-arubacx/"
description: "SNMP::Info::Layer3::ArubaCX – SNMP Interface to L3 Devices running ArubaOS-CX"
---

<p>SNMP::Info::Layer3::ArubaCX – SNMP Interface to L3 Devices running ArubaOS-CX</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $cx = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $cx-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for devices running ArubaOS-CX</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::IEEE802_Bridge</dt> 
 
<dt>SNMP::Info::IEEE802dot3ad</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>ARUBAWIRED-FAN-MIB</i></dt> 
 
<dt><i>ARUBAWIRED-VSF-MIB</i></dt> 
 
<dt><i>ARUBAWIRED-POE-MIB</i></dt> 
 
<dt><i>ARUBAWIRED-POWERSUPPLY-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements. <p>See SNMP::Info::IEEE802_Bridge for its own MIB requirements.</p> <p>See SNMP::Info::IEEE802dot3ad for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cx-&gt;<b>stack_info()</b></dt> 
<dd>If the device supports VSF stacking and is not in standalone mode, returns a string describing the switch family and the number of stack members. Example return value: '6300M (stack of 2)'. Will return undef when VSF is not supported or when the device is VSF standalone.</dd> 
<dt>$cx-&gt;<b>model()</b></dt> 
<dd>Returns <b>stack_info()</b> if defined, otherwise will fall back to returning the model from &quot;entPhysicalModelName.1&quot;; if that's also not set, will use &quot;sysObjectID&quot; as a last resort, stripping 'arubaWiredSwitch' from the value.</dd> 
<dt>$cx-&gt;<b>vendor()</b></dt> 
<dd>Returns (lowercased) value for &quot;entPhysicalMfgName.1&quot;, or 'aruba'.</dd> 
<dt>$cx-&gt;<b>os()</b></dt> 
<dd>Returns 'arubaos-cx'.</dd> 
<dt>$cx-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version. Either &quot;entPhysicalSoftwareRev.1&quot; or extracted from &quot;sysDescr&quot;.</dd> 
<dt>$cx-&gt;<b>fan()</b></dt> 
<dd>Returns a string with status information for all fans listed in &quot;ARUBAWIRED-FAN-MIB&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::IEEE802_Bridge</h3>
<p>See documentation in SNMP::Info::IEEE802_Bridge for details.</p> <h3>Globals imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$cx-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied by PoE ports, in milliwatts. (&quot;arubaWiredPoePethPsePortAveragePower&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd> 
<dt>&quot;v_name&quot;</dt>
<dt>&quot;qb_i_vlan&quot;</dt>
<dt>&quot;i_vlan_type&quot;</dt>
<dt>&quot;qb_v_egress&quot;</dt>
<dt>&quot;qb_cv_egress&quot;</dt>
<dt>&quot;qb_v_untagged&quot;</dt>
<dt>&quot;qb_cv_untagged&quot;</dt>
<dd>All overridden to return the VLAN data structures that we'd expect for a device that implements &quot;Q-BRIDGE-MIB&quot;, but with data from SNMP::Info::IEEE8021_Bridge at PBB 1.</dd> 

</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802_Bridge</h3>
<p>See documentation in SNMP::Info::IEEE802_Bridge for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p>
