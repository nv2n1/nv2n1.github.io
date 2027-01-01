---
title: "SNMP::Info::Layer3::BayRS(3)"
name: "snmp-info-layer3-bayrs"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-bayrs/"
description: "SNMP::Info::Layer3::BayRS – SNMP Interface to Avaya/Nortel routers running BayRS."
---

<p>SNMP::Info::Layer3::BayRS – SNMP Interface to Avaya/Nortel routers running BayRS.</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $bayrs = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $bayrs-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Abstraction subclass for routers running Avaya/Nortel BayRS.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>Wellfleet-HARDWARE-MIB</i></dt> 
 
<dt><i>Wellfleet-MODULE-MIB</i></dt> 
 
<dt><i>Wellfleet-OSPF-MIB</i></dt> 
 
<dt><i>Wellfleet-DOT1QTAG-CONFIG-MIB</i></dt> 
 
<dt><i>Wellfleet-CSMACD-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$bayrs-&gt;<b>model()</b></dt> 
<dd>Returns the model of the BayRS router. Will translate between the MIB model and the common model with this map :  <pre>    C&lt;%MODEL_MAP = (
        'acefn'     =&gt; 'FN',
        'aceln'     =&gt; 'LN',
        'acecn'     =&gt; 'CN',
        'afn'       =&gt; 'AFN',
        'in'        =&gt; 'IN',
        'an'        =&gt; 'AN',
        'arn'       =&gt; 'ARN',
        'sys5000'   =&gt; '5000',
        'freln'     =&gt; 'BLN',
        'frecn'     =&gt; 'BCN',
        'frerbln'   =&gt; 'BLN-2',
        'asn'       =&gt; 'ASN',
        'asnzcable' =&gt; 'ASN-Z',
        'asnbcable' =&gt; 'ASN-B',
        );&gt;
    </pre> </dd> 
<dt>$bayrs-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$bayrs-&gt;<b>os()</b></dt> 
<dd>Returns 'bayrs'</dd> 
<dt>$bayrs-&gt;<b>os_ver()</b></dt> 
<dd>Returns the software version extracted from &quot;sysDescr&quot;</dd> 
<dt>$bayrs-&gt;<b>serial()</b></dt> 
<dd>Returns (&quot;wfHwBpSerialNumber&quot;) after conversion to ASCII decimal</dd> 
<dt>$bayrs-&gt;<b>root_ip()</b></dt> 
<dd>Returns the primary IP used to communicate with the router. <p>Returns the first found: CLIP (CircuitLess IP), (&quot;wfOspfRouterId&quot;), or undefined.</p> </dd>
</dl> <h3>Globals imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<p>Note: These methods do not support partial table fetches, a partial can be passed but the entire table will be returned.</p> <h3>Overrides</h3>
<dl> 
<dt>$bayrs-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to the map between IID and physical Port. <p>The physical port name is stripped to letter and numbers to signify port type and slot port (S11) if the default platform naming was maintained. Otherwise the port is the interface description.</p> </dd> 
<dt>$bayrs-&gt;<b>i_name()</b></dt> 
<dd>Returns (&quot;ifDescr&quot;) along with VLAN name (&quot;wfDot1qTagCfgVlanName&quot;) for VLAN interfaces.</dd> 
<dt>$bayrs-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to hash. Maps port operational duplexes to IIDs for Ethernet interfaces.</dd> 
<dt>$bayrs-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash. Maps port admin duplexes to IIDs for Ethernet interfaces.</dd> 
<dt>$bayrs-&gt;<b>i_vlan()</b></dt> 
<dd>Returns reference to hash. Maps port VLAN ID to IIDs.</dd> 
<dt>$bayrs-&gt;<b>i_pvid()</b></dt> 
<dd>Returns reference to hash. Maps port VLAN ID to IIDs.</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>Wellfleet-HARDWARE-MIB</i> and <i>Wellfleet-MODULE-MIB</i>.</p>
<dl> 
<dt>$bayrs-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key and Value: Integer. The index is created by combining the slot, module, and position into a five or six digit integer. Slot can be either one or two digits while the module and position are each two digits padded with leading zero if required.</dd> 
<dt>$bayrs-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type. This class only returns container and module types.</dd> 
<dt>$bayrs-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$bayrs-&gt;<b>e_name()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name.</dd> 
<dt>$bayrs-&gt;<b>e_hwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Hardware version.</dd> 
<dt>$bayrs-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: avaya.</dd> 
<dt>$bayrs-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number.</dd> 
<dt>$bayrs-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$bayrs-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component/sub-component as defined in <i>Wellfleet-HARDWARE-MIB</i> for processors and link modules or <i>Wellfleet-MODULE-MIB</i> for hardware modules.</dd> 
<dt>$bayrs-&gt;<b>e_fwver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Firmware revision. Only available on processors.</dd> 
<dt>$bayrs-&gt;<b>e_swver()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Software revision. Only available on processors.</dd> 
<dt>$bayrs-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity. A value of zero indicates	this entity is not contained in any other entity.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h2>Data Munging Callback Subroutines</h2>
<dl> 
<dt>$bayrs-&gt;<b>munge_hw_rev()</b></dt> 
<dd>Converts octets to a decimal major.minor string.</dd> 
<dt>$bayrs-&gt;<b>munge_wf_serial()</b></dt> 
<dd>Coverts octets to a decimal string.</dd>
</dl>
