---
title: "SNMP::Info::Layer7::Stormshield(3)"
name: "snmp-info-layer7-stormshield"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-layer7-stormshield/"
description: "SNMP::Info::Layer7::Stormshield – SNMP Interface to Stormshield Network Security appliances"
---

<p>SNMP::Info::Layer7::Stormshield – SNMP Interface to Stormshield Network Security appliances</p> <h2>AUTHORS</h2>
<p>Rob Woodward</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $Stormshield = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myfirewall',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $Stormshield-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p>Subclass for Stormshield Network Security (SNS) appliances</p>
<p>The module supports both High Availability (HA) and non-HA Stormshield appliances.</p>
<p>- Scalar globals such as serial number, model and OS version are retrieved <br/> from &quot;STORMSHIELD-PROPERTY-MIB&quot;. - Since ENTITY-MIB is not available on the device, a set of &quot;e_*&quot; methods is <br/> provided based on &quot;STORMSHIELD-HA-MIB&quot; tables to approximate ENTITY-like <br/> information for HA nodes.</p> <h3>High Availability (HA) Devices (HA-derived e_* methods)</h3>
<p>For HA devices, the module uses the &quot;STORMSHIELD-HA-MIB&quot; to build ENTITY-like methods:</p>
<dl> 
<dt>Serial Number table: &quot;snsFwSerial&quot; (.1.3.6.1.4.1.11256.1.11.7.1.2)</dt> 
 
<dt>Model table: &quot;snsModel&quot; (.1.3.6.1.4.1.11256.1.11.7.1.4)</dt> 
 
<dt>Version table: &quot;snsVersion&quot; (.1.3.6.1.4.1.11256.1.11.7.1.5)</dt> 
 
<dt>HA license table: &quot;snsHALicence&quot; (.1.3.6.1.4.1.11256.1.11.7.1.6)</dt> 

</dl>
<p>Note: While &quot;snsNodeIndex&quot; exists in the HA MIB, it is &quot;MAX-ACCESS not-accessible&quot; and cannot be fetched directly; the &quot;e_index&quot; method uses the row indices of the HA tables (e.g., &quot;snsFwSerial&quot;) as identity mapping.</p>
<p>Example SNMP walk for model: <br/> snmpwalk -v2c -On .1.3.6.1.4.1.11256.1.11.7.1.4 <br/> .1.3.6.1.4.1.11256.1.11.7.1.4.0 = STRING: &quot;SN-S-Series-220&quot; <br/> .1.3.6.1.4.1.11256.1.11.7.1.4.1 = STRING: &quot;SN-S-Series-220&quot;</p> <h3>Non-HA Devices (Property MIB globals)</h3>
<p>The module uses the &quot;STORMSHIELD-PROPERTY-MIB&quot; for single nodes or the primary cluster node:</p>
<dl> 
<dt>Serial Number: &quot;snsSerialNumber&quot; (.1.3.6.1.4.1.11256.1.18.3)</dt> 
 
<dt>Model: &quot;snsModel&quot; (.1.3.6.1.4.1.11256.1.18.1)</dt> 
 
<dt>Version: &quot;snsVersion&quot; (.1.3.6.1.4.1.11256.1.18.2)</dt> 

</dl>
<p>Example SNMP walk for model: <br/> snmpwalk -v2c -On .1.3.6.1.4.1.11256.1.18 <br/> .1.3.6.1.4.1.11256.1.18.1.0 = STRING: &quot;SN-S-Series-220&quot;</p> <h3>Inherited Classes</h3>
<dl> 
<dt>SNMP::Info::Layer7</dt> 

</dl> <h3>Required MIBs</h3>
<dl> 
<dt>Inherited Classes' MIBs</dt> 
<dd>See SNMP::Info::Layer7 for its own MIB requirements.</dd> 
<dt>STORMSHIELD-HA-MIB</dt> 
<dd>Required for High Availability (HA) Stormshield appliances.</dd> 
<dt>STORMSHIELD-PROPERTY-MIB</dt> 
<dd>Required for both single nodes and clusters.</dd>
</dl> <h2>GLOBALS</h2>
<p>These are methods that return scalar value from SNMP</p>
<dl> 
<dt>$Stormshield-&gt;<b>vendor()</b></dt> 
<dd>Returns 'stormshield'.</dd> 
<dt>$Stormshield-&gt;<b>name()</b></dt> 
<dd>Returns snsProductProperty.snsSystemName if available, regular sysName otherwise</dd> 
<dt>$Stormshield-&gt;<b>os()</b></dt> 
<dd>Returns 'SNS'.</dd> 
<dt>$Stormshield-&gt;<b>os_ver()</b></dt> 
<dd>Release extracted from &quot;STORMSHIELD-PROPERTY-MIB&quot;.</dd> 
<dt>$Stormshield-&gt;<b>model()</b></dt> 
<dd>Model extracted from &quot;STORMSHIELD-PROPERTY-MIB&quot;.</dd> 
<dt>$Stormshield-&gt;<b>serial()</b></dt> 
<dd>Returns serial number extracted from &quot;STORMSHIELD-PROPERTY-MIB&quot;.</dd>
</dl> <h3>Globals imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$Stormshield-&gt;<b>e_index()</b></dt> 
<dd>Returns an identity mapping of HA node row indices inferred from &quot;STORMSHIELD-HA-MIB&quot; tables; key = iid, value = iid.</dd> 
<dt>$Stormshield-&gt;<b>e_class()</b></dt> 
<dd>Returns reference to hash: key = iid, value = 'chassis'.</dd> 
<dt>$Stormshield-&gt;<b>e_name()</b></dt> 
<dd>Returns reference to hash: key = iid, value = 'chassis.&lt;iid&gt;'.</dd> 
<dt>$Stormshield-&gt;<b>e_vendor()</b></dt> 
<dd>Returns reference to hash: key = iid, value = 'stormshield'.</dd> 
<dt>$Stormshield-&gt;<b>e_descr()</b></dt> 
<dd>Returns reference to hash: key = iid, value = '&lt;model&gt; &lt;licence&gt; &lt;serial&gt; &lt;version&gt;' assembled from HA tables: &quot;snsModel&quot;, &quot;snsHALicence&quot;, &quot;snsFwSerial&quot;, and &quot;snsVersion&quot;.</dd> 
<dt>$Stormshield-&gt;<b>e_model()</b></dt> 
<dd>Returns reference to hash: key = iid, value = model (from &quot;snsModel&quot;).</dd> 
<dt>$Stormshield-&gt;<b>e_swver()</b></dt> 
<dd>Returns reference to hash: key = iid, value = software version (from &quot;snsVersion&quot;).</dd> 
<dt>$Stormshield-&gt;<b>e_serial()</b></dt> 
<dd>Returns reference to hash: key = iid, value = serial (from &quot;snsFwSerial&quot;).</dd> 
<dt>$Stormshield-&gt;<b>interfaces()</b></dt> 
<dd>Override interface details with STORMSHIELD_IF_MIB</dd>
</dl> <h3>Overrides</h3>
<dl> 
<dt>$Stormshield-&gt;<b>i_name()</b></dt> 
<dd>Returns reference to hash: key = ifIndex, value = interface name from STORMSHIELD_IF_MIB.</dd> 
<dt>$Stormshield-&gt;<b>i_alias()</b></dt> 
<dd>Returns reference to hash: key = ifIndex, value = interface alias from STORMSHIELD_IF_MIB.</dd> 
<dt>$Stormshield-&gt;<b>i_description()</b></dt> 
<dd>Returns reference to hash: key = ifIndex, value = interface description from STORMSHIELD_IF_MIB.</dd> 
<dt>$Stormshield-&gt;<b>i_type()</b></dt> 
<dd>Returns reference to hash: key = ifIndex, value = interface type from STORMSHIELD_IF_MIB.</dd> 
<dt>$Stormshield-&gt;<b>i_index()</b></dt> 
<dd>Returns reference to hash: key = ifIndex, value = interface index from STORMSHIELD_IF_MIB.</dd>
</dl> <h3>Table Methods imported from SNMP::Info::Layer7</h3>
<p>See documentation in SNMP::Info::Layer7 for details.</p>
