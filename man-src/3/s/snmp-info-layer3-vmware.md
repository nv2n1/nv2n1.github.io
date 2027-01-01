---
title: "SNMP::Info::Layer3::VMware(3)"
name: "snmp-info-layer3-vmware"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-vmware/"
description: "SNMP::Info::Layer3::VMware – SNMP Interface to VMware ESXi"
---

<p>SNMP::Info::Layer3::VMware – SNMP Interface to VMware ESXi</p> <h2>AUTHORS</h2>
<p>Max Kosmach</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $host = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myhost',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $host-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for VMware ESXi</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::IEEE802dot3ad</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>VMWARE-SYSTEM-MIB</i></dt> 
 
<dt><i>VMWARE-PRODUCTS-MIB</i></dt> 

</dl> <h3>Inherited Classes' MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::IEEE802dot3ad for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$vmware-&gt;<b>vendor()</b></dt> 
<dd>Returns 'vmware'.</dd> 
<dt>$vmware-&gt;<b>os()</b></dt> 
<dd>Returns the value of &quot;vmwProdName.0&quot;.</dd> 
<dt>$vmware-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version specified as major-update.patch.build (ex. 5.1.0-3.55.2583090). <p>(&quot;vmwProdVersion&quot;)-(&quot;vmwProdUpdate&quot;).(&quot;vmwProdPatch&quot;).(&quot;vmwProdBuild&quot;)</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p>
