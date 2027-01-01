---
title: "SNMP::Info::Layer2::Centillion(3)"
name: "snmp-info-layer2-centillion"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer2-centillion/"
description: "SNMP::Info::Layer2::Centillion – SNMP Interface to Nortel Centillion based ATM Switches"
---

<p>SNMP::Info::Layer2::Centillion – SNMP Interface to Nortel Centillion based ATM Switches</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $centillion = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $centillion-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Centillion device through SNMP.</p>
<p>Note: This class supports version 4.X and 5.X which are VLAN based rather than bridge group based.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info</dt> 
 
<dt>SNMP::Info::Bridge</dt> 
 
<dt>SNMP::Info::NortelStack</dt> 
 
<dt>SNMP::Info::SONMP</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>CENTILLION-DOT3-EXTENSIONS-MIB</i></dt> 
 
<dt><i>S5-COMMON-STATS-MIB</i></dt> 
 
<dt><i>CENTILLION-VLAN-MIB</i></dt> 
 
<dt><i>CENTILLION-CONFIG-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;REQUIREMENTS&quot; in SNMP::Info for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::Bridge for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::NortelStack for its own MIB requirements.</p> <p>See &quot;Required MIBs&quot; in SNMP::Info::SONMP for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$centillion-&gt;<b>vendor()</b></dt> 
<dd>Returns 'nortel'</dd> 
<dt>$centillion-&gt;<b>model()</b></dt> 
<dd>Cross references $centillion-&gt;<b>id()</b> to the <i>SYNOPTICS-MIB</i> and returns the results. <p>Removes &quot;sreg-&quot; from the model name</p> </dd> 
<dt>$centillion-&gt;<b>os()</b></dt> 
<dd>Returns 'centillion'</dd> 
<dt>$centillion-&gt;<b>tftp_action()</b></dt> 
<dd>(&quot;sysTFTPStart&quot;)</dd> 
<dt>$centillion-&gt;<b>tftp_host()</b></dt> 
<dd>(&quot;sysTFTPIpAddress&quot;)</dd> 
<dt>$centillion-&gt;<b>tftp_file()</b></dt> 
<dd>(&quot;sysTFTPFileName&quot;)</dd> 
<dt>$centillion-&gt;<b>tftp_type()</b></dt> 
<dd>(&quot;sysTFTPFileType&quot;)</dd> 
<dt>$centillion-&gt;<b>tftp_result()</b></dt> 
<dd>(&quot;sysTFTPResult&quot;)</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$centillion-&gt;<b>index_factor()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Number representing the number of ports reserved per slot within the device MIB. Returns 256.</dd> 
<dt>$centillion-&gt;<b>slot_offset()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Offset if slot numbering does not start at 0. Returns 0.</dd>
</dl> <h3>Globals imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p> <h3>Globals imported from SNMP::Info::Bridge</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Bridge for details.</p> <h3>Globals imported from SNMP::Info::NortelStack</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::NortelStack for details.</p> <h3>Global Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::SONMP for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$centillion-&gt;<b>interfaces()</b></dt> 
<dd> <pre>    Returns reference to the map between IID and physical Port.
    Slot and port numbers on the Passport switches are determined by the
    formula:
      port = index % 256
      slot = int(index / 256)
    The physical port name is returned as slot.port.
    </pre> </dd> 
<dt>$centillion-&gt;<b>i_duplex()</b></dt> 
<dd>Returns reference to map of IIDs to current link duplex</dd> 
<dt>$centillion-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of IIDs to admin duplex setting</dd> 
<dt>$centillion-&gt;<b>i_ignore()</b></dt> 
<dd>Returns reference to hash of IIDs to ignore.</dd> 
<dt>$centillion-&gt;<b>fw_mac()</b></dt> 
<dd>(&quot;s5CmSNodeMacAddr&quot;)</dd> 
<dt>$centillion-&gt;<b>fw_port()</b></dt> 
<dd>(&quot;s5CmSNodeIfIndx&quot;)</dd> 
<dt>$centillion-&gt;<b>bp_index()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the Bridge Table.</dd> 
<dt>$centillion-&gt;<b>i_vlan()</b></dt> 
<dd>Returns a mapping between &quot;ifIndex&quot; and the VLAN.</dd>
</dl> <h3>Centillion 802.3 Extension Table (&quot;cnDot3ExtnTable&quot;)</h3>
<dl> 
<dt>$centillion-&gt;<b>centillion_p_index()</b></dt> 
<dd>Returns reference to hash. Maps table IIDs to Interface IIDs <p>(&quot;cnDot3ExtnIfIndex&quot;)</p> </dd> 
<dt>$centillion-&gt;<b>centillion_p_duplex()</b></dt> 
<dd>Returns reference to hash. Maps port operational duplexes to IIDs <p>(&quot;cnDot3ExtnIfOperConnectionType&quot;)</p> </dd> 
<dt>$centillion-&gt;<b>rc_centillion_p_duplex_admin()</b></dt> 
<dd>Returns reference to hash. Maps port admin duplexes to IIDs <p>(&quot;cnDot3ExtnIfAdminConnectionType&quot;)</p> </dd>
</dl> <h3>Centillion VLAN Table (&quot;cnVlanPortMemberTable&quot;)</h3>
<dl> 
<dt>$centillion-&gt;<b>centillion_i_vlan_index()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: Index <p>(&quot;cnVlanPortMemberIfIndex&quot;)</p> </dd> 
<dt>$centillion-&gt;<b>centillion_i_vlan()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: VLAN ID <p>(&quot;cnVlanPortMemberVID&quot;)</p> </dd> 
<dt>$centillion-&gt;<b>centillion_i_vlan_type()</b></dt> 
<dd>Returns reference to hash. Key: Table entry, Value: VLAN Type <p>(&quot;cnVlanPortMemberIngressType&quot;)</p> </dd>
</dl> <h3>Table Methods imported from SNMP::Info</h3>
<p>See documentation in &quot;USAGE&quot; in SNMP::Info for details.</p> <h3>Table Methods imported from SNMP::Info::Bridge</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Bridge for details.</p> <h3>Table Methods imported from SNMP::Info::NortelStack</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::NortelStack for details.</p> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p>
