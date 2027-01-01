---
title: "SNMP::Info::Layer3::Cumulus(3)"
name: "snmp-info-layer3-cumulus"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-cumulus/"
description: "SNMP::Info::Layer3::Cumulus – SNMP Interface to Cumulus Networks Devices"
---

<p>SNMP::Info::Layer3::Cumulus – SNMP Interface to Cumulus Networks Devices</p> <h2>AUTHORS</h2>
<p>Oliver Gorwits - based on Layer3::NetSNMP implementation</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $cumulus = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myrouter',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $cumulus-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Cumulus Networks devices</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>UCD-SNMP-MIB</i></dt> 
 
<dt><i>NET-SNMP-TC</i></dt> 
 
<dt><i>HOST-RESOURCES-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer3 for its own MIB requirements. <p>See SNMP::Info::IEEE802dot3ad for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$cumulus-&gt;<b>vendor()</b></dt> 
<dd>Returns 'cumulus networks'.</dd> 
<dt>$cumulus-&gt;<b>os()</b></dt> 
<dd>Returns 'cumulus'.</dd> 
<dt>$cumulus-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;.</dd> 
<dt>$cumulus-&gt;<b>uptime()</b></dt> 
<dd>Returns the system uptime instead of the agent uptime. NOTE: discontinuity timers and other Time Stamp based objects are based on agent uptime, so use <b>orig_uptime()</b>.</dd> 
<dt>$l3-&gt;<b>model()</b></dt> 
<dd>Returns the chassis type.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Globals imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p> <h2>TABLE ENTRIES</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$cumulus-&gt;<b>interfaces()</b></dt> 
<dd>Uses the <b>i_name()</b> field.</dd> 
<dt>$cumulus-&gt;<b>i_ignore()</b></dt> 
<dd>Ignores interfaces with an &quot;@&quot; in them.</dd> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::IEEE802dot3ad</h3>
<p>See documentation in SNMP::Info::IEEE802dot3ad for details.</p>
