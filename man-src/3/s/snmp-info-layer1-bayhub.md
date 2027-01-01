---
title: "SNMP::Info::Layer1::Bayhub(3)"
name: "snmp-info-layer1-bayhub"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer1-bayhub/"
description: "SNMP::Info::Layer1::Bayhub – SNMP Interface to Bay/Nortel/Avaya Hubs"
---

<p>SNMP::Info::Layer1::Bayhub – SNMP Interface to Bay/Nortel/Avaya Hubs</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code>    #Let SNMP::Info determine the correct subclass for you.
    my $bayhub = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
    my $class = $bayhub-&gt;class();
    print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Provides abstraction to the configuration information obtainable from a Bay hub device through SNMP. Also provides device MAC to port mapping through the proprietary MIB.</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer2</dt> 
 
<dt>SNMP::Info::NortelStack</dt> 
 
<dt>SNMP::Info::SONMP</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>S5-ETHERNET-COMMON-MIB</i></dt> 
 
<dt><i>S5-COMMON-STATS-MIB</i></dt> 

</dl> <h3>Inherited MIBs</h3>
<p>See &quot;Required MIBs&quot; in SNMP::Info::Layer2 for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::NortelStack for its MIB requirements.</p>
<p>See &quot;Required MIBs&quot; in SNMP::Info::SONMP for its MIB requirements.</p> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$bayhub-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$bayhub-&gt;<b>os()</b></dt> 
<dd>Returns 'bay_hub'</dd> 
<dt>$bayhub-&gt;<b>model()</b></dt> 
<dd>Cross references $bayhub-&gt;<b>id()</b> to the <i>SYNOPTICS-MIB</i> and returns the results. <p>Removes either Baystack Hub, 5000, or 5005 depending on the model.</p> </dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$bayhub-&gt;<b>layers()</b></dt> 
<dd>Returns 00000011. Class emulates Layer 2 functionality through proprietary MIBs.</dd> 
<dt>$bayhub-&gt;<b>index_factor()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Number representing the number of ports reserved per slot within the device MIB. Returns 256.</dd> 
<dt>$bayhub-&gt;<b>slot_offset()</b></dt> 
<dd>Required by SNMP::Info::SONMP. Offset if slot numbering does not start at 0. Returns 0.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer2</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Global Methods imported from SNMP::Info::NortelStack</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::NortelStack for details.</p> <h3>Global Methods imported from SNMP::Info::SONMP</h3>
<p>See &quot;GLOBALS&quot; in SNMP::Info::SONMP for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p> <h3>Overrides</h3>
<dl> 
<dt>$bayhub-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to map of IIDs to Interface index. <p>Since hubs do not support &quot;ifIndex&quot;, the interface index is created using the formula (board * 256 + port).</p> </dd> 
<dt>$bayhub-&gt;<b>interfaces()</b></dt> 
<dd>Returns reference to map of IIDs to physical ports.</dd> 
<dt>$bayhub-&gt;<b>i_duplex()</b></dt> 
<dd>Returns half, hubs do not support full duplex.</dd> 
<dt>$bayhub-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns half, hubs do not support full duplex.</dd> 
<dt>$bayhub-&gt;<b>i_speed()</b></dt> 
<dd>Returns interface speed.</dd> 
<dt>$bayhub-&gt;<b>i_up()</b></dt> 
<dd>Returns (&quot;s5EnPortLinkStatus&quot;) for each port. Translates on/off to up/down.</dd> 
<dt>$bayhub-&gt;<b>i_up_admin()</b></dt> 
<dd>Returns (&quot;s5EnPortPartStatus&quot;) for each port.</dd> 
<dt>$bayhub-&gt;set_i_up_admin(state, ifIndex)</dt> 
<dd>Sets port state, must be supplied with state and port &quot;ifIndex&quot; <p>State choices are 'up' or 'down'</p> <p>Example: <br/> my %if_map = reverse %{$bayhub-&gt;<b>interfaces()</b>}; <br/> $bayhub-&gt;set_i_up_admin('down', $if_map{'1.1'}) <br/> or die &quot;Couldn't change port state. &quot;,$bayhub-&gt;<b>error</b>(1);</p> </dd> 
<dt>$bayhub-&gt;<b>bp_index()</b></dt> 
<dd>Simulates bridge MIB by returning reference to a hash containing the index for both the keys and values.</dd> 
<dt>$bayhub-&gt;<b>fw_port()</b></dt> 
<dd>Returns reference to map of IIDs of the &quot;S5-COMMON-STATS-MIB::s5CmSNodeTable&quot; to the Interface index.</dd> 
<dt>$bayhub-&gt;<b>fw_mac()</b></dt> 
<dd>(&quot;s5CmSNodeMacAddr&quot;)</dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> Information</h3>
<p>These devices do not support <i>ENTITY-MIB</i>. These methods emulate Physical Table methods using <i>S5-CHASSIS-MIB</i>. See &quot;TABLE METHODS&quot; in SNMP::Info::NortelStack for details.</p>
<dl> 
<dt>$bayhub-&gt;<b>e_index()</b></dt> 
<dd>Returns <b>ns_e_index()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_class()</b></dt> 
<dd>Returns <b>ns_e_class()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_descr()</b></dt> 
<dd>Returns <b>ns_e_descr()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_name()</b></dt> 
<dd>Returns <b>ns_e_name()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_fwver()</b></dt> 
<dd>Returns <b>ns_e_fwver()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_hwver()</b></dt> 
<dd>Returns <b>ns_e_hwver()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_parent()</b></dt> 
<dd>Returns <b>ns_e_parent()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_pos()</b></dt> 
<dd>Returns <b>ns_e_pos()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_serial()</b></dt> 
<dd>Returns <b>ns_e_serial()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_swver()</b></dt> 
<dd>Returns <b>ns_e_swver()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_type()</b></dt> 
<dd>Returns <b>ns_e_type()</b>.</dd> 
<dt>$bayhub-&gt;<b>e_vendor()</b></dt> 
<dd>Returns <b>ns_e_vendor()</b>.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer2</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::Layer2 for details.</p> <h3>Table Methods imported from SNMP::Info::NortelStack</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::NortelStack for details.</p> <h3>Table Methods imported from SNMP::Info::SONMP</h3>
<p>See &quot;TABLE METHODS&quot; in SNMP::Info::SONMP for details.</p>
