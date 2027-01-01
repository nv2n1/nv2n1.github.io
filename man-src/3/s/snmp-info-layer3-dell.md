---
title: "SNMP::Info::Layer3::Dell(3)"
name: "snmp-info-layer3-dell"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-dell/"
description: "SNMP::Info::Layer3::Dell – SNMP Interface to Dell Power Connect Network Devices"
---

<p>SNMP::Info::Layer3::Dell – SNMP Interface to Dell Power Connect Network Devices</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $dell = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $dell-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from an Dell Power Connect device through SNMP. D-Link and the IBM BladeCenter Gigabit Ethernet Switch Module also use this module based upon MIB support.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>
<p>my $dell = new SNMP::Info::Layer3::Dell(...);</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>DELL-REF-MIB</i></dt> 
 
<dt><i>Dell-Vendor-MIB</i></dt> 
 
<dt><i>RADLAN-COPY-MIB</i></dt> 
 
<dt><i>RADLAN-HWENVIROMENT</i></dt> 
 
<dt><i>RADLAN-Physicaldescription-MIB</i></dt> 
 
<dt><i>RADLAN-rlInterfaces</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See classes listed above for their required MIBs.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$dell-&gt;<b>os_ver()</b></dt> 
<dd>(&quot;productIdentificationVersion&quot;)</dd> 
<dt>$dell-&gt;<b>dell_id_name()</b></dt> 
<dd>(&quot;productIdentificationDisplayName&quot;)</dd> 
<dt>$dell-&gt;<b>model()</b></dt> 
<dd>Returns model type. Returns numeric from (&quot;productIdentificationDisplayName&quot;) if available, otherwise if returns <b>description()</b>.</dd> 
<dt>$dell-&gt;<b>vendor()</b></dt> 
<dd>Returns 'dell', 'dlink', or 'ibm' based upon the IANA enterprise number in <b>id()</b>. Defaults to 'dlink'.</dd> 
<dt>$dell-&gt;<b>os()</b></dt> 
<dd>Returns 'dell', 'dlink', or 'ibm' based upon the IANA enterprise number in <b>id()</b>. Defaults to 'dlink'.</dd> 
<dt>$dell-&gt;<b>fan()</b></dt> 
<dd>Return the status of all fans from the <i>Dell-Vendor-MIB</i></dd> 
<dt>$dell-&gt;<b>ps1_type()</b></dt> 
<dd>Return the type of the first power supply from the <i>Dell-Vendor-MIB</i></dd> 
<dt>$dell-&gt;<b>ps2_type()</b></dt> 
<dd>Return the type of the second power supply from the <i>Dell-Vendor-MIB</i></dd> 
<dt>$dell-&gt;<b>ps1_status()</b></dt> 
<dd>Return the status of the first power supply from the <i>Dell-Vendor-MIB</i></dd> 
<dt>$dell-&gt;<b>ps2_status()</b></dt> 
<dd>Return the status of the second power supply from the <i>Dell-Vendor-MIB</i></dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$dell-&gt;<b>serial()</b></dt> 
<dd>Returns serial number. Returns (&quot;rlPhdUnitGenParamSerialNum&quot;) if available, otherwise uses the Layer3 serial method.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>RADLAN Interface Table (&quot;swIfTable&quot;)</h3>
<dl> 
<dt>$dell-&gt;<b>dell_duplex_admin()</b></dt> 
<dd>(&quot;swIfDuplexAdminMode&quot;)</dd> 
<dt>$dell-&gt;<b>dell_duplex()</b></dt> 
<dd>(&quot;swIfDuplexOperMode&quot;)</dd> 
<dt>$dell-&gt;<b>dell_tag_mode()</b></dt> 
<dd>(&quot;swIfTaggedMode&quot;)</dd> 
<dt>$dell-&gt;<b>dell_i_type()</b></dt> 
<dd>(&quot;swIfType&quot;)</dd> 
<dt>$dell-&gt;<b>dell_fc_admin()</b></dt> 
<dd>(&quot;swIfFlowControlMode&quot;)</dd> 
<dt>$dell-&gt;<b>dell_speed_admin()</b></dt> 
<dd>(&quot;swIfSpeedAdminMode&quot;)</dd> 
<dt>$dell-&gt;<b>dell_auto()</b></dt> 
<dd>(&quot;swIfSpeedDuplexAutoNegotiation&quot;)</dd> 
<dt>$dell-&gt;<b>dell_fc()</b></dt> 
<dd>(&quot;swIfOperFlowControlMode&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$dell-&gt;<b>interfaces()</b></dt> 
<dd>Returns the map between SNMP Interface Identifier (iid) and physical port name. Uses name if available instead of description since descriptions are sometimes not unique.</dd> 
<dt>$dell-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex.</dd> 
<dt>$dell-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of iid to current link administrative duplex setting.</dd> 
<dt>$dell-&gt;<b>qb_fdb_index()</b></dt> 
<dd>Returns nothing to work around incorrect indexing of &quot;dot1qTpFdbTable&quot;</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p>
