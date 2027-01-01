---
title: "SNMP::Info::Layer3::Timetra(3)"
name: "snmp-info-layer3-timetra"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-timetra/"
description: "SNMP::Info::Layer3::Timetra – SNMP Interface to Alcatel-Lucent SR"
---

<p>SNMP::Info::Layer3::Timetra – SNMP Interface to Alcatel-Lucent SR</p> <h2>AUTHOR</h2>
<p>Bill Fenner</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $alu = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $alu-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Alcatel-Lucent Service Routers</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>TIMETRA-GLOBAL-MIB</i></dt> 
 
<dt><i>TIMETRA-LLDP-MIB</i></dt> 
 
<dt><i>TIMETRA-PORT-MIB</i></dt> 
 
<dt><i>TIMETRA-CHASSIS-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$alu-&gt;<b>vendor()</b></dt> 
<dd>Returns 'nokia'</dd> 
<dt>$alu-&gt;<b>os()</b></dt> 
<dd>Returns 'TiMOS'</dd> 
<dt>$alu-&gt;<b>os_ver()</b></dt> 
<dd>Grabs the version string from &quot;sysDescr&quot;.</dd> 
<dt>$alu-&gt;<b>model()</b></dt> 
<dd>Tries to combine series and model extracted from $alu-&gt;<b>id()</b> to one of the product MIBs. <p>Removes 'tmnxModel' from the name for readability.</p> </dd> 
<dt>$alu-&gt;<b>fan()</b></dt> 
<dd>Return the status of all fans from the <i>TIMETRA-CHASSIS-MIB</i>. Returns a string indicating the number of fans 'OK' or identification of any fan without a 'Ok' operating status.</dd> 
<dt>$alu-&gt;<b>ps1_status()</b></dt> 
<dd>Return the status of the first power supply in each chassis from the <i>TIMETRA-CHASSIS-MIB</i>.</dd> 
<dt>$alu-&gt;<b>ps2_status()</b></dt> 
<dd>Return the status of the second power supply in each chassis from the <i>TIMETRA-CHASSIS-MIB</i>.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$alu-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex.</dd> 
<dt>$alu-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting.</dd> 
<dt>$alu-&gt;<b>agg_ports()</b></dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$alu-&gt;<b>interfaces()</b></dt> 
<dd>Returns &quot;ifName&quot;, since the default Layer3 &quot;ifDescr&quot; varies based upon the transceiver inserted.</dd> 
<dt>$alu-&gt;<b>lldp_if()</b></dt> 
<dd>Returns the mapping to the SNMP Interface Table. Utilizes (&quot;ifIndex&quot;) from the (&quot;tmnxLldpRemEntry &quot;) index.</dd>
</dl> <h3>LLDP Remote Table (&quot;lldpRemTable&quot;) uses (&quot;TIMETRA-LLDP-MIB::tmnxLldpRemTable&quot;)</h3>
<dl> 
<dt>$alu-&gt;<b>lldp_rem_id_type()</b></dt> 
<dd>(&quot;tmnxLldpRemChassisIdSubtype&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_id()</b></dt> 
<dd>(&quot;tmnxLldpRemChassisId&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_pid_type()</b></dt> 
<dd>(&quot;tmnxLldpRemPortIdSubtype&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_pid()</b></dt> 
<dd>(&quot;tmnxLldpRemPortId&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_desc()</b></dt> 
<dd>(&quot;tmnxLldpRemPortDesc&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_sysname()</b></dt> 
<dd>(&quot;tmnxLldpRemSysName&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_sysdesc()</b></dt> 
<dd>(&quot;tmnxLldpRemSysDesc&quot;)</dd> 
<dt>$alu-&gt;<b>lldp_rem_sys_cap()</b></dt> 
<dd>(&quot;tmnxLldpRemSysCapEnabled&quot;)</dd>
</dl> <h3>Entity Table</h3>
<dl> 
<dt>$alu-&gt;<b>e_index()</b></dt> 
<dd>(&quot;tmnxHwIndex&quot;)</dd> 
<dt>$alu-&gt;<b>e_class()</b></dt> 
<dd>Chassis, Module, Fan, Power Supply ... <p>(&quot;tmnxHwClass&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_descr()</b></dt> 
<dd>Human Friendly <p>(&quot;tmnxHwName&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_fwver()</b></dt> 
<dd>(&quot;tmnxHwFirmwareCodeVersion&quot;)</dd> 
<dt>$alu-&gt;<b>e_fru()</b></dt> 
<dd>BOOLEAN. Is a Field Replaceable unit? <p>(&quot;tmnxHwIsFRU&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_model()</b></dt> 
<dd>Model Name of Entity. <p>(&quot;tmnxHwMfgBoardNumber&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_name()</b></dt> 
<dd>More computer friendly name of entity. <p>(&quot;tmnxHwName&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_parent()</b></dt> 
<dd>0 if root. <p>(&quot;tmnxHwContainedIn&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_pos()</b></dt> 
<dd>The relative position among all entities sharing the same parent. <p>(&quot;tmnxHwParentRelPos&quot;)</p> </dd> 
<dt>$alu-&gt;<b>e_serial()</b></dt> 
<dd>(&quot;tmnxHwSerialNumber&quot;)</dd> 
<dt>$alu-&gt;<b>e_swver()</b></dt> 
<dd>(&quot;tmnxHwSoftwareCodeVersion&quot;)</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$alu-&gt;<b>munge_tmnx_state()</b></dt> 
<dd>Removes 'deviceState' or 'device' from &quot;TmnxDeviceState&quot; strings.</dd> 
<dt>$alu-&gt;<b>munge_tmnx_e_class()</b></dt> 
<dd>Attempts to normalize &quot;tmnxHwClass&quot; to an &quot;IANAPhysicalClass&quot;.</dd> 
<dt>$alu-&gt;<b>munge_tmnx_e_swver()</b></dt> 
<dd>Extracts the software version from &quot;tmnxHwSoftwareCodeVersion&quot; string.</dd>
</dl>
