---
title: "SNMP::Info::Layer3::Foundry(3)"
name: "snmp-info-layer3-foundry"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-foundry/"
description: "SNMP::Info::Layer3::Foundry – SNMP Interface to Ruckus (Brocade / Foundry Networks) ICX switches."
---

<p>SNMP::Info::Layer3::Foundry – SNMP Interface to Ruckus (Brocade / Foundry Networks) ICX switches.</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $foundry = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class = $foundry-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to information obtainable from Ruckus ICX switches (Brocade / Foundry Networks) devices through SNMP. See inherited classes' documentation for inherited methods.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3;</dt> 
 
<dt>SNMP::Info::FDP;</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>BROCADE-PRODUCTS-MIB</i></dt> 
 
<dt><i>FOUNDRY-SN-ROOT-MIB</i></dt> 
 
<dt><i>FOUNDRY-SN-AGENT-MIB</i></dt> 
 
<dt><i>FOUNDRY-SN-SWITCH-GROUP-MIB</i></dt> 
 
<dt><i>FOUNDRY-SN-STACKING-MIB</i></dt> 
 
<dt><i>FDRY-POE-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::FDP for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$foundry-&gt;<b>model()</b></dt> 
<dd>Returns model type. Checks $foundry-&gt;<b>id()</b> against the <i>FOUNDRY-SN-ROOT-MIB</i> and removes '&quot;sn&quot;' and '&quot;Switch&quot;'. EdgeIron models determined through <i>ENTITY-MIB</i>.</dd> 
<dt>$foundry-&gt;<b>vendor()</b></dt> 
<dd>Returns 'brocade'</dd> 
<dt>$foundry-&gt;<b>os()</b></dt> 
<dd>Returns 'brocade'</dd> 
<dt>$foundry-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version</dd> 
<dt>$foundry-&gt;<b>mac()</b></dt> 
<dd>Returns MAC Address of root port. <p>(&quot;ifPhysAddress.1&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>chassis()</b></dt> 
<dd>Returns Chassis type. <p>(&quot;entPhysicalDescr.1&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>serial()</b></dt> 
<dd>Returns serial number of device.</dd> 
<dt>$foundry-&gt;<b>temp()</b></dt> 
<dd>Returns the chassis temperature <p>(&quot;snChasActualTemperature&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>ps1_type()</b></dt> 
<dd>Returns the description for the first power supply. <p>(&quot;snChasPwrSupplyDescription.1&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>ps1_status()</b></dt> 
<dd>Returns the status of the first power supply. <p>(&quot;snChasPwrSupplyOperStatus.1&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>ps2_type()</b></dt> 
<dd>Returns the description for the second power supply. <p>(&quot;snChasPwrSupplyDescription.2&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>ps2_status()</b></dt> 
<dd>Returns the status of the second power supply. <p>(&quot;snChasPwrSupplyOperStatus.2&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>fan()</b></dt> 
<dd>Returns the status of the chassis fan. <p>(&quot;snChasFanOperStatus.1&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>img_ver()</b></dt> 
<dd>Returns device image version. <p>(&quot;snAgImgVer.0&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>ch_serial()</b></dt> 
<dd>Returns chassis serial number. <p>(&quot;snChasSerNum.0&quot;)</p> </dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::FDP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::FDP for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$foundry-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to hash of interface names to iids.</dd> 
<dt>$foundry-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash of interfaces to be ignored. <p>Ignores interfaces with descriptions of tunnel,loopback,null</p> </dd> 
<dt>$foundry-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash of interface link duplex status. <p>Crosses $foundry-&gt;<b>sw_duplex()</b> with $foundry-&gt;<b>sw_index()</b></p> </dd> 
<dt>$foundry-&gt;<b>i_stp_state()</b></dt> 
<dd>Returns the mapping of (&quot;dot1dStpPortState&quot;) to the interface index (iid).</dd> 
<dt>$foundry-&gt;<b>agg_ports()</b></dt> 
<dd>Returns a HASH reference mapping from slave to master port for each member of a port bundle on the device. Keys are ifIndex of the slave ports, Values are ifIndex of the corresponding master ports.</dd>
</dl> <h3><i>ENTITY-MIB</i> Information</h3>
<p><i>ENTITY-MIB</i> is supported on the Brocade NetIron XMR, NetIron MLX, MLXe, NetIron CES, NetIron CER, and older EdgeIron series devices. For other devices which do not support it, these methods emulate Physical Table methods using <i>FOUNDRY-SN-AGENT-MIB</i>. See Pseudo <i>ENTITY-MIB</i> information below for details on brcd_e_* methods.</p>
<dl> 
<dt>$foundry-&gt;<b>e_index()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalDescr&quot;, this will try <b>brcd_e_index()</b>. <p>Note that this is based on &quot;entPhysicalDescr&quot; due to implementation details of <b>SNMP::Info::Entity::e_index()</b>.</p> </dd> 
<dt>$foundry-&gt;<b>e_class()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalClass&quot;, this will try <b>brcd_e_class()</b>.</dd> 
<dt>$foundry-&gt;<b>e_descr()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalDescr&quot;, this will try <b>brcd_e_descr()</b>.</dd> 
<dt>$foundry-&gt;<b>e_name()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalName&quot;, this will try <b>brcd_e_name()</b>.</dd> 
<dt>$foundry-&gt;<b>e_parent()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalContainedIn&quot;, this will try <b>brcd_e_parent()</b>.</dd> 
<dt>$foundry-&gt;<b>e_pos()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalParentRelPos&quot;, this will try <b>brcd_e_pos()</b>.</dd> 
<dt>$foundry-&gt;<b>e_serial()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalSerialNum&quot;, this will try <b>brcd_e_serial()</b>.</dd> 
<dt>$foundry-&gt;<b>e_type()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalVendorType&quot;, this will try <b>brcd_e_type()</b>.</dd> 
<dt>$foundry-&gt;<b>e_vendor()</b></dt> 
<dd>If the device doesn't support &quot;entPhysicalMfgName&quot;, this will try <b>brcd_e_vendor()</b>.</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>FOUNDRY-SN-AGENT-MIB</i>.</p>
<dl> 
<dt>$foundry-&gt;<b>brcd_e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Integer, Indices are combined into an integer, each index is two digits padded with leading zero if required.</dd> 
<dt>$foundry-&gt;<b>brcd_e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. <p>Returns 'stack' for the stack master in an active stack, 'chassis' for base switches that contain modules, and 'module' for others.</p> </dd> 
<dt>$foundry-&gt;<b>brcd_e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name <p>(&quot;snAgentConfigModule2Description&quot;) or (&quot;snAgentConfigModuleDescription&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>brcd_e_name()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name</dd> 
<dt>$foundry-&gt;<b>brcd_e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: brocade</dd> 
<dt>$foundry-&gt;<b>brcd_e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number <p>Serial number is $foundry-&gt;<b>serial()</b> for a stack master unit and (&quot;snAgentConfigModule2SerialNumber&quot;) or (&quot;snAgentConfigModuleSerialNumber&quot;) for all others.</p> </dd> 
<dt>$foundry-&gt;<b>brcd_e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component/sub-component as defined under &quot;snAgentConfigModule2Type&quot; or &quot;snAgentConfigModule2Type&quot; in <i>FOUNDRY-SN-AGENT-MIB</i>.</dd> 
<dt>$foundry-&gt;<b>brcd_e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent. <p>(&quot;s5ChasComSubIndx&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>brcd_e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>brcd_e_index()</b> for the entity which 'contains' this entity. A value of zero indicates this entity is not contained in any other entity.</dd>
</dl> <h3>Foundry Switch Port Information Table (&quot;snSwPortIfTable&quot;)</h3>
<dl> 
<dt>$foundry-&gt;<b>sw_index()</b></dt> 
<dd>Returns reference to hash. Maps Table to Interface IID. <p>(&quot;snSwPortIfIndex&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>sw_duplex()</b></dt> 
<dd>Returns reference to hash. Current duplex status for switch ports. <p>(&quot;snSwPortInfoChnMode&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>sw_type()</b></dt> 
<dd>Returns reference to hash. Current Port Type . <p>(&quot;snSwPortInfoMediaType&quot;)</p> </dd> 
<dt>$foundry-&gt;<b>sw_speed()</b></dt> 
<dd>Returns reference to hash. Current Port Speed. <p>(&quot;snSwPortInfoSpeed&quot;)</p> </dd>
</dl> <h3>Power Over Ethernet Port Table</h3>
<p>These methods emulate the <i>POWER-ETHERNET-MIB</i> Power Source Entity (PSE) Port Table &quot;pethPsePortTable&quot; methods using the <i>FDRY-POE-MIB</i> Power over Ethernet Port Table &quot;snAgentPoePortTable&quot;.</p>
<dl> 
<dt>$foundry-&gt;<b>peth_port_ifindex()</b></dt> 
<dd>Creates an index of module.port to align with the indexing of the &quot;pethPsePortTable&quot; with a value of &quot;ifIndex&quot;. The module defaults 1 if otherwise unknown.</dd> 
<dt>$foundry-&gt;<b>peth_port_admin()</b></dt> 
<dd>Administrative status: is this port permitted to deliver power? <p>&quot;pethPsePortAdminEnable&quot;</p> </dd> 
<dt>$foundry-&gt;<b>peth_port_status()</b></dt> 
<dd>Current status: is this port delivering power.</dd> 
<dt>$foundry-&gt;<b>peth_port_class()</b></dt> 
<dd>Device class: if status is delivering power, this represents the 802.3af class of the device being powered.</dd> 
<dt>$foundry-&gt;<b>peth_port_neg_power()</b></dt> 
<dd>The power, in milliwatts, that has been committed to this port. This value is derived from the 802.3af class of the device being powered.</dd> 
<dt>$foundry-&gt;<b>peth_port_power()</b></dt> 
<dd>The power, in milliwatts, that the port is delivering.</dd>
</dl> <h3>Power Over Ethernet Module Table</h3>
<p>These methods emulate the <i>POWER-ETHERNET-MIB</i> Main Power Source Entity (PSE) Table &quot;pethMainPseTable&quot; methods using the <i>FDRY-POE-MIB</i> Power over Ethernet Port Table &quot;snAgentPoeModuleTable &quot;.</p>
<dl> 
<dt>$foundry-&gt;<b>peth_power_watts()</b></dt> 
<dd>The power supply's capacity, in watts.</dd> 
<dt>$foundry-&gt;<b>peth_power_status()</b></dt> 
<dd>The power supply's operational status.</dd> 
<dt>$foundry-&gt;<b>peth_power_consumption()</b></dt> 
<dd>How much power, in watts, this power supply has been committed to deliver.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::FDP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::FDP for details.</p> <h2>SET METHODS</h2>
<p>These are methods that provide SNMP set functionality for overridden methods or provide a simpler interface to complex set operations. See &quot;SETTING DATA VIA SNMP&quot; in SNMP::Info for general information on set operations.</p>
<dl> 
<dt>$foundry-&gt;set_i_vlan ( vlan, ifIndex )</dt> 
<dd>Changes an access (untagged) port VLAN, must be supplied with the numeric VLAN ID and port &quot;ifIndex&quot;. This method should only be used on end station (non-trunk) ports.  <pre>  Example:
  my %if_map = reverse %{$foundry-&gt;interfaces()};
  $foundry-&gt;set_i_vlan('2', $if_map{'FastEthernet0/1'})
    or die &quot;Couldn't change port VLAN. &quot;,$foundry-&gt;error(1);
    </pre> </dd>
</dl>
