---
title: "SNMP::Info::Layer3::Tasman(3)"
name: "snmp-info-layer3-tasman"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer3-tasman/"
description: "SNMP::Info::Layer3::Tasman – SNMP Interface to Avaya Secure Routers"
---

<p>SNMP::Info::Layer3::Tasman – SNMP Interface to Avaya Secure Routers</p> <h2>AUTHOR</h2>
<p>Eric Miller</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $tasman = new SNMP::Info(
                        AutoSpecify =&gt; 1,
                        Debug       =&gt; 1,
                        # These arguments are passed directly to SNMP::Session
                        DestHost    =&gt; 'myswitch',
                        Community   =&gt; 'public',
                        Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $tasman-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Avaya Secure Routers</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer3</dt> 
 
<dt>SNMP::Info::MAU</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt><i>NT-ENTERPRISE-DATA-MIB</i></dt> 
 
<dt><i>SYSTEM-MIB</i></dt> 
 
<dt><i>CHASSIS-MIB</i></dt> 
 
<dt><i>ENVIRONMENT-MIB</i></dt> 
 
<dt>Inherited Classes' MIBs</dt> 
<dd>See &quot;Required MIBs&quot; in SNMP::Info::Layer3 for its own MIB requirements. <p>See &quot;Required MIBs&quot; in SNMP::Info::MAU for its own MIB requirements.</p> </dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar values from SNMP</p>
<dl> 
<dt>$tasman-&gt;<b>vendor()</b></dt> 
<dd>Returns 'avaya'</dd> 
<dt>$tasman-&gt;<b>model()</b></dt> 
<dd>Tries to get the model from &quot;nnchassisModel&quot; and if not available cross references $tasman-&gt;<b>id()</b> to <i>NT-ENTERPRISE-DATA-MIB</i>. <p>Substitutes 'SR' for 'ntSecureRouter' in the name for readability.</p> </dd> 
<dt>$tasman-&gt;<b>os()</b></dt> 
<dd>Returns 'tasman'</dd> 
<dt>$tasman-&gt;<b>os_ver()</b></dt> 
<dd>Grabs the os version from &quot;nnsysVersion&quot;</dd> 
<dt>$tasman-&gt;<b>ps1_type()</b></dt> 
<dd>(&quot;nnenvPwrsupType.1&quot;)</dd> 
<dt>$tasman-&gt;<b>ps1_status()</b></dt> 
<dd>(&quot;nnenvPwrsupStatus.1&quot;)</dd> 
<dt>$tasman-&gt;<b>ps2_type()</b></dt> 
<dd>(&quot;nnenvPwrsupType.2&quot;)</dd> 
<dt>$tasman-&gt;<b>ps2_status()</b></dt> 
<dd>(&quot;nnenvPwrsupStatus.2&quot;)</dd> 
<dt>$tasman-&gt;<b>nn_sys_ver()</b></dt> 
<dd>(&quot;nnsysVersion.0&quot;)</dd> 
<dt>$tasman-&gt;<b>nn_ch_model()</b></dt> 
<dd>(&quot;nnchassisModel.0&quot;)</dd> 
<dt>$tasman-&gt;<b>nn_ch_op_stat()</b></dt> 
<dd>(&quot;nnchassisOperStatus.0&quot;)</dd> 
<dt>$tasman-&gt;<b>nn_ch_serial()</b></dt> 
<dd>(&quot;nnchassisSerialNumber.0&quot;)</dd> 
<dt>$tasman-&gt;<b>serial()</b></dt> 
<dd>Tries both (&quot;nnchassisOperStatus&quot;) and (&quot;nnchassisSerialNumber&quot;) as oid was redefined between versions.</dd>
</dl> <h3>Global Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Global Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;GLOBALS&quot; in SNMP::Info::MAU for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$tasman-&gt;<b>i_duplex_admin()</b></dt> 
<dd>Returns reference to hash of iid to administrative duplex setting. <p>First checks for fixed gigabit ports which are always full duplex. Next checks the port administrative speed (&quot;portAdminSpeed&quot;) which if set to autonegotiate then the duplex will also autonegotiate, otherwise it uses the reported port duplex (&quot;portDuplex&quot;).</p> </dd> 
<dt>$tasman-&gt;<b>i_speed_admin()</b></dt> 
<dd>Returns reference to hash of iid to administrative speed setting. <p>&quot;portAdminSpeed&quot;</p> </dd>
</dl> <h3>Pseudo <i>ENTITY-MIB</i> information</h3>
<p>These methods emulate <i>ENTITY-MIB</i> Physical Table methods using <i>CHASSIS-MIB</i>.</p>
<dl> 
<dt>$tasman-&gt;<b>e_index()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Integer.</dd> 
<dt>$tasman-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: General hardware type.</dd> 
<dt>$tasman-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Human friendly name</dd> 
<dt>$tasman-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: avaya</dd> 
<dt>$tasman-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Serial number</dd> 
<dt>$tasman-&gt;<b>e_pos()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The relative position among all entities sharing the same parent.</dd> 
<dt>$tasman-&gt;<b>e_type()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: Type of component/sub-component.</dd> 
<dt>$tasman-&gt;<b>e_parent()</b></dt> 
<dd>Returns reference to hash. Key: IID, Value: The value of <b>e_index()</b> for the entity which 'contains' this entity. A value of zero indicates	this entity is not contained in any other entity.</dd> 
<dt>$entity-&gt;<b>e_fru()</b></dt> 
<dd>BOOLEAN. Is a Field Replaceable unit?</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer3</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::Layer3 for details.</p> <h3>Table Methods imported from SNMP::Info::MAU</h3>
<p>See documentation in &quot;TABLE METHODS&quot; in SNMP::Info::MAU for details.</p>
