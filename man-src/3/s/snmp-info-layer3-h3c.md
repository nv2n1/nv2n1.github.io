---
title: "SNMP::Info::Layer3::H3C(3)"
name: "snmp-info-layer3-h3c"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-h3c/"
description: "SNMP::Info::Layer3::H3C – SNMP Interface to L3 Devices, H3C & HP A-series"
---

<p>SNMP::Info::Layer3::H3C – SNMP Interface to L3 Devices, H3C &amp; HP A-series</p> <h2>AUTHORS</h2>
<p>Jeroen van Ingen</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $h3c = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $h3c-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for H3C &amp; HP A-series devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::IEEE802dot3ad</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>HH3C-LswDEVM-MIB</i></dt> 
 
<dt><i>HH3C-LswINF-MIB</i></dt> 
 
<dt><i>HH3C-LSW-DEV-ADM-MIB</i></dt> 
 
<dt><i>HH3C-PRODUCT-ID-MIB</i></dt> 
 
<dt><i>HH3C-ENTITY-VENDORTYPE-OID-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::IEEE802dot3ad for its own MIB requirements. <p>See SNMP::Info::Layer3 for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$h3c-&gt;<b>model()</b></dt> 
<dd>Returns the model from &quot;sysObjectID&quot; or &quot;entPhysicalClass&quot;.</dd> 
<dt>$h3c-&gt;<b>vendor()</b></dt> 
<dd>Returns value for &quot;entPhysicalMfgName.1&quot;.</dd> 
<dt>$h3c-&gt;<b>os()</b></dt> 
<dd>Returns the OS extracted from &quot;sysDescr&quot;.</dd> 
<dt>$h3c-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version. Either &quot;entPhysicalSoftwareRev.2&quot; or extracted from &quot;sysDescr&quot;.</dd> 
<dt>$h3c-&gt;<b>qb_fdb_index()</b></dt> 
<dd>overwritten to always return empty hash as implementation on h3c is broken.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$h3c-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash. Increments value of IID if port is to be ignored. <p>Ignores loopback</p> </dd> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p>
