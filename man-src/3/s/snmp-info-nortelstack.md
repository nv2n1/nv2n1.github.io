---
title: "SNMP::Info::NortelStack(3)"
name: "snmp-info-nortelstack"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-nortelstack/"
description: "SNMP::Info::NortelStack – SNMP Interface to the Avaya/Nortel S5-AGENT-MIB and S5-CHASSIS-MIB"
---

<p>SNMP::Info::NortelStack – SNMP Interface to the Avaya/Nortel S5-AGENT-MIB and S5-CHASSIS-MIB</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $stack = new SNMP::Info(
                    AutoSpecify =&gt; 1,
                    Debug       =&gt; 1,
                    # These arguments are passed directly on to SNMP::Session
                    DestHost    =&gt; 'myswitch',
                    Community   =&gt; 'public',
                    Version     =&gt; 2
                    )
    or die "Can't connect to DestHost.\n";
 my $class = $stack-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>SNMP::Info::NortelStack is a subclass of SNMP::Info that provides an interface to <i>S5-AGENT-MIB</i> and <i>S5-CHASSIS-MIB</i>. These MIBs are used across the Avaya/Nortel Stackable Ethernet Switches (BayStack), as well as, older Nortel devices such as the Centillion family of ATM switches.</p>
<p>Use or create in a subclass of SNMP::Info. Do not use directly.</p> <h3>Inherited Classes</h3>
<p>None.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>S5-AGENT-MIB</i></dt> 
 
<dt><i>S5-CHASSIS-MIB</i></dt> 
 
<dt><i>S5-ROOT-MIB</i> and <i>S5-TCS-MIB</i> are required by the other MIBs.</dt> 

</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$stack-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from (&quot;s5AgInfoVer&quot;)</dd> 
<dt>$stack-&gt;<b>os_bin()</b></dt> 
<dd>Returns the firmware version extracted from (&quot;s5AgInfoVer&quot;)</dd> 
<dt>$stack-&gt;<b>serial()</b></dt> 
<dd>Returns serial number of the chassis <p>(&quot;s5ChasSerNum&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_ag_ver()</b></dt> 
<dd>Returns the version of the agent in the form 'major.minor.maintenance[letters]'. <p>(&quot;s5AgInfoVer&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_op_mode()</b></dt> 
<dd>Returns the stacking mode. <p>(&quot;s5AgSysCurrentOperationalMode&quot;)</p> </dd> 
<dt>$stack-&gt;<b>tftp_action()</b></dt> 
<dd>This object is used to download or upload a config file or an image file. <p>(&quot;s5AgInfoFileAction&quot;)</p> </dd> 
<dt>$stack-&gt;<b>tftp_result()</b></dt> 
<dd>Returns the status of the latest action as shown by $stack-&gt;<b>tftp_action()</b>. <p>(&quot;s5AgInfoFileStatus&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_auto_pvid()</b></dt> 
<dd>Returns the value indicating whether adding a port as a member of a VLAN automatically results in its PVID being set to be the same as that VLAN ID. <p>(&quot;s5AgSysAutoPvid&quot;)</p> </dd> 
<dt>$stack-&gt;<b>tftp_file()</b></dt> 
<dd>Name of the binary configuration file that will be downloaded/uploaded when the $stack-&gt;<b>tftp_action()</b> object is set. <p>(&quot;s5AgSysBinaryConfigFilename&quot;)</p> </dd> 
<dt>$stack-&gt;<b>tftp_host()</b></dt> 
<dd>The IP address of the TFTP server for all TFTP operations. <p>(&quot;s5AgSysTftpServerAddress&quot;)</p> </dd> 
<dt>$stack-&gt;<b>vlan()</b></dt> 
<dd>Returns the VLAN ID of the system's management VLAN. <p>(&quot;s5AgSysManagementVlanId&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ch_ser()</b></dt> 
<dd>Returns the serial number of the chassis. <p>(&quot;s5ChasSerNum&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_cfg_chg()</b></dt> 
<dd>Returns the total number of configuration changes (other than attachment changes, or physical additions or removals) in the chassis that have been detected since cold/warm start. <p>(&quot;s5ChasGblConfChngs&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_cfg_time()</b></dt> 
<dd>Returns the value of &quot;sysUpTime&quot; when the last configuration change (other than attachment changes, or physical additions or removals) in the chassis was detected. <p>(&quot;s5ChasGblConfLstChng&quot;)</p> </dd>
</dl> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Agent Interface Table (&quot;s5AgMyIfTable&quot;)</h3>
<dl> 
<dt>$stack-&gt;<b>i_cfg_file()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Name of the file <p>(&quot;s5AgMyIfCfgFname&quot;)</p> </dd> 
<dt>$stack-&gt;<b>i_cfg_host()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: IP address of the load server <p>(&quot;s5AgMyIfLdSvrAddr&quot;)</p> </dd>
</dl> <h3>Chassis Components Table (&quot;s5ChasComTable&quot;)</h3>
<dl> 
<dt>$stack-&gt;<b>ns_com_grp_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the chassis level group which contains this component. <p>(&quot;s5ChasComGrpIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_com_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the component in the group. For modules in the 'board' group, this is the slot number. <p>(&quot;s5ChasComIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_com_sub_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the sub-component in the component. <p>(&quot;s5ChasComSubIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_com_type()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Type <p>(&quot;s5ChasComType&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_com_descr()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Description <p>(&quot;s5ChasComDescr&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_com_ver()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Version <p>(&quot;s5ChasComVer&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_com_serial()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Serial Number <p>(&quot;s5ChasComSerNum&quot;)</p> </dd>
</dl> <h3>Storage Area Table (&quot;s5ChasStoreTable&quot;)</h3>
<dl> 
<dt>$stack-&gt;<b>ns_store_grp_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the chassis level group. <p>(&quot;s5ChasStoreGrpIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_store_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the group. <p>(&quot;s5ChasStoreComIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_store_sub_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the sub-component. <p>(&quot;s5ChasStoreSubIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_store_idx()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index of the storage area. <p>(&quot;s5ChasStoreIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_store_type()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Type <p>(&quot;s5ChasStoreType&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_store_size()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Size <p>(&quot;s5ChasStoreCurSize&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_store_ver()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Version <p>(&quot;s5ChasStoreCntntVer&quot;)</p> </dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>S5-CHASSIS-MIB</i>.</p>
<dl> 
<dt>$stack-&gt;<b>ns_e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Integer, Indices are combined into a six digit integer, each index is two digits padded with leading zero if required.</dd> 
<dt>$stack-&gt;<b>ns_e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type (&quot;s5ChasGrpDescr&quot;). <p>Group is stripped from the string. Values may be Supervisory Module, Back Plane, Board, Power Supply, Sensor, Fan, Clock, Unit.</p> </dd> 
<dt>$stack-&gt;<b>ns_e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name <p>(&quot;s5ChasComDescr&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_e_name()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name</dd> 
<dt>$stack-&gt;<b>ns_e_hwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Hardware version <p>(&quot;s5ChasComVer&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: avaya</dd> 
<dt>$stack-&gt;<b>ns_e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number <p>(&quot;s5ChasComSerNum&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent. <p>(&quot;s5ChasComSubIndx&quot;)</p> </dd> 
<dt>$stack-&gt;<b>ns_e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component/sub-component as defined under &quot;s5ChasComTypeVal&quot; in <i>S5-REG-MIB</i>.</dd> 
<dt>$stack-&gt;<b>ns_e_fwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Firmware revision. <p>Value of &quot;s5ChasStoreCntntVer&quot; for entries with rom, boot, or firmware in &quot;s5ChasStoreType&quot;.</p> </dd> 
<dt>$stack-&gt;<b>ns_e_swver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Software revision. <p>Value of &quot;s5ChasStoreCntntVer&quot; for entries with &quot;flash&quot; in &quot;s5ChasStoreType&quot;.</p> </dd> 
<dt>$stack-&gt;<b>ns_e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>ns_e_index()</b> for the entity which 'contains' this entity. A value of zero indicates	this entity is not contained in any other entity.</dd>
</dl> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$stack-&gt;<b>munge_ns_grp_type()</b></dt> 
<dd>Munges &quot;s5ChasGrpType&quot; into an &quot;ENTITY-MIB PhysicalClass&quot; equivalent.</dd>
</dl>
