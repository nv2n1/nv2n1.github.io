---
title: "SNMP::Info::Layer2::HP(3)"
name: "snmp-info-layer2-hp"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-hp/"
description: "SNMP::Info::Layer2::HP – SNMP Interface to HP Procurve Switches"
---

<p>SNMP::Info::Layer2::HP – SNMP Interface to HP Procurve Switches</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $hp = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $hp-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a HP ProCurve Switch via SNMP.</p>
<p>Note: Some HP Switches will connect via SNMP version 1, but a lot of config data will not be available. Make sure you try and connect with Version 2 first, and then fail back to version 1.</p>
<p>For speed or debugging purposes you can call the subclass directly, but not after determining a more specific class using the method above.</p>

<pre> my $hp = new SNMP::Info::Layer2::HP(...);
</pre> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>RFC1271-MIB</i></dt> 
<dd>Included in V2 mibs from Cisco</dd> 
<dt><i>HP-ICF-OID</i></dt> 
<dd>(this MIB new with SNMP::Info 0.8)</dd> 
<dt><i>STATISTICS-MIB</i></dt> 
 
<dt><i>NETSWITCH-MIB</i></dt> 
 
<dt><i>CONFIG-MIB</i></dt> 
 
<dt><i>HP-ICF-BRIDGE</i></dt> 
 
<dt><i>HP-ICF-POE-MIB</i></dt> 
 
<dt><i>HP-ICF-CHASSIS</i></dt> 
 
<dt><i>SEMI-MIB</i></dt> 
 
<dt><i>HP-SWITCH-PL-MIB</i></dt> 
 
<dt><i>BLADETYPE4-NETWORK-MIB</i></dt> 

</dl>
<p>The last four MIBs listed are from HP and can be found at &lt;http://www.hp.com/rnd/software&gt; or &lt;http://www.hp.com/rnd/software/MIBs.htm&gt;</p> <h2>Change Log</h2>
<p>Version 0.4 - Removed <i>ENTITY-MIB</i> e_*() methods to separate sub-class - SNMP::Info::Entity</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$hp-&gt;<b>cpu()</b></dt> 
<dd>Returns CPU Utilization in percentage.</dd> 
<dt>$hp-&gt;<b>log()</b></dt> 
<dd>Returns all the log entries from the switch's log that are not Link up or down messages.</dd> 
<dt>$hp-&gt;<b>mem_free()</b></dt> 
<dd>Returns bytes of free memory</dd> 
<dt>$hp-&gt;<b>mem_total()</b></dt> 
<dd>Return bytes of total memory</dd> 
<dt>$hp-&gt;<b>mem_used()</b></dt> 
<dd>Returns bytes of used memory</dd> 
<dt>$hp-&gt;<b>model()</b></dt> 
<dd>Returns the model number of the HP Switch. Will translate between the HP Part number and the common model number with this map :  <pre> %MODEL_MAP = (
    'J8131A' =&gt; 'WAP-420-WW',
    'J8130A' =&gt; 'WAP-420-NA',
    'J8133A' =&gt; 'AP520WL',
    'J8680A' =&gt; '9408sl',
    'J9091A' =&gt; '8212zl',
    'J9475A' =&gt; '8206zl',
    'J9265A' =&gt; '6600ml-24XG',
    'J9264A' =&gt; '6600ml-24G-4XG',
    'J9263A' =&gt; '6600ml-24G',
    'J9452A' =&gt; '6600-48G-4XG',
    'J9451A' =&gt; '6600-48G',
    'J8474A' =&gt; '6410cl-6XG',
    'J8433A' =&gt; '6400cl-6XG',
    'J8992A' =&gt; '6200yl-24G',
    'J4902A' =&gt; '6108',
    'J8698A' =&gt; '5412zl',
    'J8719A' =&gt; '5408yl',
    'J8697A' =&gt; '5406zl',
    'J8718A' =&gt; '5404yl',
    'J4819A' =&gt; '5308XL',
    'J4850A' =&gt; '5304XL',
    'J8773A' =&gt; '4208vl',
    'J8770A' =&gt; '4204vl',
    'J8772A' =&gt; '4202vl-72',
    'J9032A' =&gt; '4202vl-68G',
    'J9031A' =&gt; '4202vl-68',
    'J8771A' =&gt; '4202vl-48G',
    'J4865A' =&gt; '4108GL',
    'J4887A' =&gt; '4104GL',
    'J9588A' =&gt; '3800-48G-PoE+-4XG',
    'J9574A' =&gt; '3800-48G-PoE+-4SFP+',
    'J9586A' =&gt; '3800-48G-4XG',
    'J9576A' =&gt; '3800-48G-4SFP+',
    'J9584A' =&gt; '3800-24SFP-2SFP+',
    'J9587A' =&gt; '3800-24G-PoE+-2XG',
    'J9573A' =&gt; '3800-24G-PoE+-2SFP+',
    'J9585A' =&gt; '3800-24G-2XG',
    'J9575A' =&gt; '3800-24G-2SFP+',
    'J8693A' =&gt; '3500yl-48G-PWR',
    'J8692A' =&gt; '3500yl-24G-PWR',
    'J9473A' =&gt; '3500-48-PoE',
    'J9472A' =&gt; '3500-48',
    'J9471A' =&gt; '3500-24-PoE',
    'J9470A' =&gt; '3500-24',
    'J4906A' =&gt; '3400cl-48G',
    'J4905A' =&gt; '3400cl-24G',
    'J4815A' =&gt; '3324XL',
    'J4851A' =&gt; '3124',
    'J9562A' =&gt; '2915-8G-PoE',
    'J9148A' =&gt; '2910al-48G-PoE+',
    'J9147A' =&gt; '2910al-48G',
    'J9146A' =&gt; '2910al-24G-PoE+',
    'J9145A' =&gt; '2910al-24G',
    'J9050A' =&gt; '2900-48G',
    'J9049A' =&gt; '2900-24G',
    'J4904A' =&gt; '2848',
    'J4903A' =&gt; '2824',
    'J9022A' =&gt; '2810-48G',
    'J9021A' =&gt; '2810-24G',
    'J8165A' =&gt; '2650-PWR',
    'J4899B' =&gt; '2650-CR',
    'J4899C' =&gt; '2650C',
    'J4899A' =&gt; '2650',
    'J8164A' =&gt; '2626-PWR',
    'J4900B' =&gt; '2626-CR',
    'J4900C' =&gt; '2626C',
    'J4900A' =&gt; '2626',
    'J9627A' =&gt; '2620-48-PoE+',
    'J9626A' =&gt; '2620-48',
    'J9624A' =&gt; '2620-24-PPoE+',
    'J9625A' =&gt; '2620-24-PoE+',
    'J9623A' =&gt; '2620-24',
    'J9565A' =&gt; '2615-8-PoE',
    'J9089A' =&gt; '2610-48-PWR',
    'J9088A' =&gt; '2610-48',
    'J9087A' =&gt; '2610-24-PWR',
    'J9086A' =&gt; '2610-24/12PWR',
    'J9085A' =&gt; '2610-24',
    'J8762A' =&gt; '2600-8-PWR',
    'J4813A' =&gt; '2524',
    'J9298A' =&gt; '2520G-8-PoE',
    'J9299A' =&gt; '2520G-24-PoE',
    'J9137A' =&gt; '2520-8-PoE',
    'J9138A' =&gt; '2520-24-PoE',
    'J4812A' =&gt; '2512',
    'J9280A' =&gt; '2510G-48',
    'J9279A' =&gt; '2510G-24',
    'J9020A' =&gt; '2510-48A',
    'J9019B' =&gt; '2510-24B',
    'J9019A' =&gt; '2510-24A',
    'J4818A' =&gt; '2324',
    'J4817A' =&gt; '2312',
    'J9449A' =&gt; '1810G-8',
    'J9450A' =&gt; '1810G-24',
    'J9029A' =&gt; '1800-8G',
    'J9028A' =&gt; '1800-24G',
 );
    </pre> </dd> 
<dt>$hp-&gt;<b>os()</b></dt> 
<dd>Returns hp</dd> 
<dt>$hp-&gt;<b>os_bin()</b></dt> 
<dd>&quot;hpSwitchRomVersion.0&quot;</dd> 
<dt>$hp-&gt;<b>os_ver()</b></dt> 
<dd>Tries to use <b>os_version()</b> and if that fails will try and cull the version from the description field.</dd> 
<dt>$hp-&gt;<b>os_version()</b></dt> 
<dd>&quot;hpSwitchOsVersion.0&quot;</dd> 
<dt>$hp-&gt;<b>serial()</b></dt> 
<dd>Returns serial number if available through SNMP</dd> 
<dt>$hp-&gt;<b>slots()</b></dt> 
<dd>Returns number of entries in $hp-&gt;e_name that have 'slot' in them.</dd> 
<dt>$hp-&gt;<b>vendor()</b></dt> 
<dd>hp</dd> 
<dt>$hp-&gt;<b>fan()</b></dt> 
<dd>Returns fan status</dd> 
<dt>$hp-&gt;<b>ps1_status()</b></dt> 
<dd>Power supply 1 status</dd> 
<dt>$hp-&gt;<b>ps2_status()</b></dt> 
<dd>Power supply 2 status</dd> 
<dt>$hp-&gt;<b>peth_port_power()</b></dt> 
<dd>Power supplied by PoE ports, in milliwatts (&quot;hpicfPoePethPsePortPower&quot;)</dd> 
<dt>$hp-&gt;<b>stp_ver()</b></dt> 
<dd>Returns what version of STP the device is running. (&quot;hpicfBridgeRstpForceVersion&quot; with fallback to inherited <b>stp_ver()</b>)</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Globals imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$hp-&gt;<b>interfaces()</b></dt> 
<dd>Uses $hp-&gt;<b>i_description()</b></dd> 
<dt>$hp-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex.</dd> 
<dt>$hp-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting.</dd> 
<dt>$hp-&gt;<b>vendor_i_type()</b></dt> 
<dd>Returns reference to hash of IIDs to HP specific port type (&quot;hpSwitchPortType&quot;).</dd> 
<dt>$hp-&gt;<b>i_name()</b></dt> 
<dd>Crosses <b>i_name()</b> with $hp-&gt;<b>e_name()</b> using $hp-&gt;<b>e_port()</b> and <b>i_alias()</b></dd> 
<dt>$hp-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Returns reference to hash of power Ethernet port table entries map back to interface index (c&lt;ifIndex&gt;)</dd> 
<dt>&quot;agg_ports&quot;</dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p> <h2>MUNGES</h2>
<dl> 
<dt><b>munge_hp_c_id()</b></dt> 
<dd>Munge for c_id which handles CDP and LLDP.</dd>
</dl> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt><b>set_i_vlan()</b></dt> 
 
<dt><b>set_i_vlan_tagged()</b></dt> 

</dl>
