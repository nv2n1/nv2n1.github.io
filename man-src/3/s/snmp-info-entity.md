---
title: "SNMP::Info::Entity(3)"
name: "snmp-info-entity"
section: "3"
letter: "s"
url: "/docs/linux/man/3-snmp-info-entity/"
description: "SNMP::Info::Entity – SNMP Interface to data stored in ENTITY-MIB. RFC 2737"
---

<p>SNMP::Info::Entity – SNMP Interface to data stored in ENTITY-MIB. RFC 2737</p> <h2>AUTHOR</h2>
<p>Max Baker</p> <h2>SYNOPSIS</h2>
<pre><code> # Let SNMP::Info determine the correct subclass for you.
 my $entity = new SNMP::Info(
                          AutoSpecify =&gt; 1,
                          Debug       =&gt; 1,
                          DestHost    =&gt; 'myswitch',
                          Community   =&gt; 'public',
                          Version     =&gt; 2
                        )
    or die "Can't connect to DestHost.\n";
 my $class      = $entity-&gt;class();
 print "SNMP::Info determined this device to fall under subclass : $class\n";</code></pre><h2>DESCRIPTION</h2>
<p><i>ENTITY-MIB</i> is used by Layer 2 devices from Brocade, Cisco, HP, and more.</p>
<p>See RFC 2737 for full details.</p>
<p>Create or use a device subclass that inherit this class. Do not use directly.</p>
<p>For debugging purposes you can call this class directly as you would SNMP::Info</p>

<pre> my $entity = new SNMP::Info::Entity (...);
</pre> <h3>Inherited Classes</h3>
<p>none.</p> <h3>Required MIBs</h3>
<dl> 
<dt><i>ENTITY-MIB</i></dt> 

</dl> <h2>GLOBALS</h2>
<p>none.</p> <h2>TABLE METHODS</h2>
<p>These are methods that return tables of information in the form of a reference to a hash.</p>
<dl> 
<dt>$entity-&gt;<b>entity_derived_serial()</b></dt> 
<dd>Tries to determine the device serial number from the <i>ENTITY-MIB</i>. Only considers serial numbers for entries without a parent, or if they are of type chassis. Looks at &quot;entPhysicalSerialNum&quot; and then &quot;entPhysicalDescr&quot; for serial number.</dd> 
<dt>$entity-&gt;<b>entity_derived_os_ver()</b></dt> 
<dd>Tries to determine the device OS version from the <i>ENTITY-MIB</i>. Only considers serial numbers for entries without a parent, or if they are of type chassis. Looks at &quot;entPhysicalSoftwareRev&quot; for the version.</dd>
</dl> <h3>Entity Table</h3>
<dl> 
<dt>$entity-&gt;<b>e_index()</b></dt> 
<dd>Index <p>(&quot;entPhysicalIndex&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_alias()</b></dt> 
<dd>Human entered, not usually used. <p>(&quot;entPhysicalAlias&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_class()</b></dt> 
<dd>Stack, Module, Container, Port ... <p>(&quot;entPhysicalClass&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_descr()</b></dt> 
<dd>Human Friendly <p>(&quot;entPhysicalClass&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_fwver()</b></dt> 
<dd>(&quot;entPhysicalFirmwareRev&quot;)</dd> 
<dt>$entity-&gt;<b>e_fru()</b></dt> 
<dd>BOOLEAN. Is a Field Replaceable unit? <p>(&quot;entPhysicalFRU&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_hwver()</b></dt> 
<dd>(&quot;entPhysicalHardwareRev&quot;)</dd> 
<dt>$entity-&gt;<b>e_id()</b></dt> 
<dd>This is human entered and not normally used. <p>(&quot;entPhysicalAssetID&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_map()</b></dt> 
<dd>See MIB. <p>(&quot;entAliasMappingIdentifier&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_model()</b></dt> 
<dd>Model Name of Entity. <p>(&quot;entPhysicalModelName&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_name()</b></dt> 
<dd>More computer friendly name of entity. Parse me. <p>(&quot;entPhysicalName&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_parent()</b></dt> 
<dd>0 if root. <p>(&quot;entPhysicalContainedIn&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_port()</b></dt> 
<dd>Maps Entity Table entries to the Interface Table (&quot;IfTable&quot;) using $entity-&gt;<b>e_map()</b></dd> 
<dt>$entity-&gt;<b>e_pos()</b></dt> 
<dd>The relative position among all entities sharing the same parent. <p>(&quot;entPhysicalParentRelPos&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_serial()</b></dt> 
<dd>(&quot;entPhysicalSerialNum&quot;)</dd> 
<dt>$entity-&gt;<b>e_swver()</b></dt> 
<dd>(&quot;entPhysicalSoftwareRev&quot;)</dd> 
<dt>$entity-&gt;<b>e_type()</b></dt> 
<dd>This is an OID, which gets munged into the object name if the right MIB is loaded. <p>(&quot;entPhysicalVendorType&quot;)</p> </dd> 
<dt>$entity-&gt;<b>e_vendor()</b></dt> 
<dd>Vendor of Module. <p>(&quot;entPhysicalMfgName&quot;)</p> </dd>
</dl>
