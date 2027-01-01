---
title: "Sys::Virt::StoragePool(3)"
name: "sys-virt-storagepool"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-storagepool/"
description: "Sys::Virt::StoragePool – Represent & manage a libvirt storage pool"
---

<p>Sys::Virt::StoragePool – Represent &amp; manage a libvirt storage pool</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::StoragePool&quot; module represents a storage pool managed by libvirt. There are a variety of storage pool implementations for LVM, Local directories/filesystems, network filesystems, disk partitioning, iSCSI, and SCSI.</p> <h2>METHODS</h2>
<dl> 
<dt>my $uuid = $pool-&gt;<b>get_uuid()</b></dt> 
<dd>Returns a 16 byte long string containing the raw globally unique identifier (UUID) for the storage pool.</dd> 
<dt>my $uuid = $pool-&gt;<b>get_uuid_string()</b></dt> 
<dd>Returns a printable string representation of the raw UUID, in the format 'XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX'.</dd> 
<dt>my $name = $pool-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the storage pool</dd> 
<dt>$pool-&gt;<b>is_active()</b></dt> 
<dd>Returns a true value if the storage pool is currently running</dd> 
<dt>$pool-&gt;<b>is_persistent()</b></dt> 
<dd>Returns a true value if the storage pool has a persistent configuration file defined</dd> 
<dt>my $xml = $pool-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the storage pool's configuration</dd> 
<dt>$pool-&gt;<b>create()</b></dt> 
<dd>Start a storage pool whose configuration was previously defined using the &quot;define_storage_pool&quot; method in Sys::Virt.</dd> 
<dt>$pool-&gt;<b>undefine()</b></dt> 
<dd>Remove the configuration associated with a storage pool previously defined with the &quot;define_storage pool&quot; method in Sys::Virt. If the storage pool is running, you probably want to use the &quot;destroy&quot; method instead.</dd> 
<dt>$pool-&gt;<b>destroy()</b></dt> 
<dd>Immediately stop the storage pool.</dd> 
<dt>$flag = $pool-&gt;<b>get_autostart()</b>;</dt> 
<dd>Return a true value if the storage pool is configured to automatically start upon boot. Return false, otherwise</dd> 
<dt>$pool-&gt;set_autostart($flag)</dt> 
<dd>Set the state of the autostart flag, which determines whether the storage pool will automatically start upon boot of the host OS</dd> 
<dt>$pool-&gt;refresh([$flags]);</dt> 
<dd>Refresh the storage pool state. Typically this will rescan the list of storage volumes. The $flags parameter is currently unused and if omitted defaults to zero.</dd> 
<dt>$pool-&gt;build([$flags]);</dt> 
<dd>Construct the storage pool if it does not exist. As an example, for a disk based storage pool this would ensure a partition table exists. The $flags parameter allows control over the build operation and if omitted defaults to zero.</dd> 
<dt>$pool-&gt;delete([$flags]);</dt> 
<dd>Delete the storage pool. The $flags parameter allows the data to be optionally wiped during delete and if omitted defaults to zero.</dd> 
<dt>$info = $pool-&gt;<b>get_info()</b></dt> 
<dd>Retrieve information about the current storage pool state. The returned hash reference has the following keys</dd>
</dl> <dl> 
<dt>state</dt> 
<dd>The current status of the storage pool. See constants later.</dd> 
<dt>capacity</dt> 
<dd>The total logical size of the storage pool</dd> 
<dt>allocation</dt> 
<dd>The current physical allocation of the storage pool</dd> 
<dt>available</dt> 
<dd>The available space for creation of new volumes. This may be less than the difference between capacity &amp; allocation if there are sizing / metadata constraints for volumes</dd>
</dl> 
<dl> 
<dt>my $nnames = $pool-&gt;<b>num_of_storage_volumes()</b></dt> 
<dd>Return the number of running volumes in this storage pool. The value can be used as the &quot;maxnames&quot; parameter to &quot;list_storage_vol_names&quot;.</dd> 
<dt>my @volNames = $pool-&gt;list_storage_vol_names($maxnames)</dt> 
<dd>Return a list of all volume names in this storage pool. The names can be used with the &quot;get_volume_by_name&quot; method.</dd> 
<dt>my @vols = $pool-&gt;<b>list_volumes()</b></dt> 
<dd>Return a list of all volumes in the storage pool. The elements in the returned list are instances of the Sys::Virt::StorageVol class. This method requires O(n) RPC calls, so the &quot;list_all_volumes&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my @volumes = $pool-&gt;list_all_volumes($flags)</dt> 
<dd>Return a list of all storage volumes associated with this pool. The elements in the returned list are instances of the Sys::Virt::StorageVol class. The $flags parameter can be used to filter the list of return storage volumes.</dd> 
<dt>my $vol = $pool-&gt;get_volume_by_name($name)</dt> 
<dd>Return the volume with a name of $name. The returned object is an instance of the Sys::Virt::StorageVol class.</dd> 
<dt>my $vol = $pool-&gt;create_volume($xml)</dt> 
<dd>Create a new volume based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::StorageVol class. If the optional &quot;clonevol&quot; is provided, data will be copied from that source volume</dd> 
<dt>my $vol = $pool-&gt;clone_volume($xml, $clonevol);</dt> 
<dd>Create a new volume based on the XML description passed into the $xml parameter. The returned object is an instance of the Sys::Virt::StorageVol class. The new volume will be populated with data from the specified clone source volume.</dd>
</dl> <h2>CONSTANTS</h2>
<p>The following sets of constants may be useful in dealing with some of the methods in this package</p> <h3>STORAGE POOL DEFINE</h3>
<p>The following constants can be used to control the behaviour of storage pool define operations</p>
<dl> 
<dt>Sys::Virt::StoragePool::DEFINE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h3>POOL STATES</h3>
<p>The following constants are useful for interpreting the &quot;state&quot; key value in the hash returned by &quot;get_info&quot;</p>
<dl> 
<dt>Sys::Virt::StoragePool::STATE_INACTIVE</dt> 
<dd>The storage pool is not currently active</dd> 
<dt>Sys::Virt::StoragePool::STATE_BUILDING</dt> 
<dd>The storage pool is still being constructed and is not ready for use yet.</dd> 
<dt>Sys::Virt::StoragePool::STATE_RUNNING</dt> 
<dd>The storage pool is running and can be queried for volumes</dd> 
<dt>Sys::Virt::StoragePool::STATE_DEGRADED</dt> 
<dd>The storage pool is running, but its operation is degraded due to a failure.</dd> 
<dt>Sys::Virt::StoragePool::STATE_INACCESSIBLE</dt> 
<dd>The storage pool is not currently accessible</dd>
</dl> <h3>DELETION MODES</h3>
<dl> 
<dt>Sys::Virt::StoragePool::DELETE_NORMAL</dt> 
<dd>Delete the pool without any attempt to scrub data</dd> 
<dt>Sys::Virt::StoragePool::DELETE_ZEROED</dt> 
<dd>Fill the allocated storage with zeros when deleting</dd>
</dl> <h3>BUILD MODES</h3>
<dl> 
<dt>Sys::Virt::StoragePool::BUILD_NEW</dt> 
<dd>Construct a new storage pool from constituent bits</dd> 
<dt>Sys::Virt::StoragePool::BUILD_RESIZE</dt> 
<dd>Resize an existing built storage pool preserving data where appropriate</dd> 
<dt>Sys::Virt::StoragePool::BUILD_REPAIR</dt> 
<dd>Repair an existing storage pool operating in degraded mode</dd> 
<dt>Sys::Virt::StoragePool::BUILD_NO_OVERWRITE</dt> 
<dd>Do not overwrite existing storage pool data</dd> 
<dt>Sys::Virt::StoragePool::BUILD_OVERWRITE</dt> 
<dd>Overwrite existing storage pool data</dd>
</dl> <h3>CREATE MODES</h3>
<p>When creating a storage pool it can be built at the same time. The following values are therefore close to their BUILD counterparts.</p>
<dl> 
<dt>Sys::Virt::StoragePool::CREATE_NORMAL</dt> 
<dd>Just create the storage pool without building it.</dd> 
<dt>Sys::Virt::StoragePool::CREATE_WITH_BUILD</dt> 
<dd>When creating new storage pool also perform pool build without any flags.</dd> 
<dt>Sys::Virt::StoragePool::CREATE_WITH_BUILD_OVERWRITE</dt> 
<dd>Create the pool and perform pool build using the BUILD_OVERWRITE flag. This is mutually exclusive to CREATE_WITH_BUILD_NO_OVERWRITE.</dd> 
<dt>Sys::Virt::StoragePool::CREATE_WITH_BUILD_NO_OVERWRITE</dt> 
<dd>Create the pool and perform pool build using the BUILD_NO_OVERWRITE flag. This is mutually exclusive to CREATE_WITH_BUILD_OVERWRITE.</dd>
</dl> <h3>XML DOCUMENTS</h3>
<p>The following constants are useful when requesting XML for storage pools</p>
<dl> 
<dt>Sys::Virt::StoragePool::XML_INACTIVE</dt> 
<dd>Return XML describing the inactive state of the storage pool.</dd>
</dl> <h2>LIST FILTERING</h2>
<p>The following constants are used to filter object lists</p>
<dl> 
<dt>Sys::Virt::StoragePool::LIST_ACTIVE</dt> 
<dd>Include storage pools which are active</dd> 
<dt>Sys::Virt::StoragePool::LIST_INACTIVE</dt> 
<dd>Include storage pools which are inactive</dd> 
<dt>Sys::Virt::StoragePool::LIST_AUTOSTART</dt> 
<dd>Include storage pools which are marked for autostart</dd> 
<dt>Sys::Virt::StoragePool::LIST_NO_AUTOSTART</dt> 
<dd>Include storage pools which are not marked for autostart</dd> 
<dt>Sys::Virt::StoragePool::LIST_PERSISTENT</dt> 
<dd>Include storage pools which are persistent</dd> 
<dt>Sys::Virt::StoragePool::LIST_TRANSIENT</dt> 
<dd>Include storage pools which are transient</dd> 
<dt>Sys::Virt::StoragePool::LIST_DIR</dt> 
<dd>Include directory storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_DISK</dt> 
<dd>Include disk storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_FS</dt> 
<dd>Include filesystem storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_ISCSI</dt> 
<dd>Include iSCSI storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_LOGICAL</dt> 
<dd>Include LVM storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_MPATH</dt> 
<dd>Include multipath storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_NETFS</dt> 
<dd>Include network filesystem storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_RBD</dt> 
<dd>Include RBD storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_SCSI</dt> 
<dd>Include SCSI storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_SHEEPDOG</dt> 
<dd>Include sheepdog storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_GLUSTER</dt> 
<dd>Include gluster storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_ZFS</dt> 
<dd>Include ZFS storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_VSTORAGE</dt> 
<dd>Include VStorage storage pools</dd> 
<dt>Sys::Virt::StoragePool::LIST_ISCSI_DIRECT</dt> 
<dd>Include direct iSCSI pools</dd>
</dl> <h3>EVENT ID CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::StoragePool::EVENT_ID_LIFECYCLE</dt> 
<dd>Storage pool lifecycle events</dd> 
<dt>Sys::Virt::StoragePool::EVENT_ID_REFRESH</dt> 
<dd>Storage pool volume refresh events</dd>
</dl> <h3>LIFECYCLE CHANGE EVENTS</h3>
<p>The following constants allow storage pool lifecycle change events to be interpreted. The events contain both a state change, and a reason though the reason is currently unused.</p>
<dl> 
<dt>Sys::Virt::StoragePool::EVENT_DEFINED</dt> 
<dd>Indicates that a persistent configuration has been defined for the storage pool</dd> 
<dt>Sys::Virt::StoragePool::EVENT_STARTED</dt> 
<dd>The storage pool has started running</dd> 
<dt>Sys::Virt::StoragePool::EVENT_STOPPED</dt> 
<dd>The storage pool has stopped running</dd> 
<dt>Sys::Virt::StoragePool::EVENT_UNDEFINED</dt> 
<dd>The persistent configuration has gone away</dd> 
<dt>Sys::Virt::StoragePool::EVENT_CREATED</dt> 
<dd>The underlying storage has been built</dd> 
<dt>Sys::Virt::StoragePool::EVENT_DELETED</dt> 
<dd>The underlying storage has been released</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2009 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
