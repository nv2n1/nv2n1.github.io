---
title: "Sys::Virt::NodeDevice(3)"
name: "sys-virt-nodedevice"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-nodedevice/"
description: "Sys::Virt::NodeDevice – Represent & manage a libvirt storage pool"
---

<p>Sys::Virt::NodeDevice – Represent &amp; manage a libvirt storage pool</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::NodeDevice&quot; module represents a storage pool managed by libvirt. There are a variety of storage pool implementations for LVM, Local directories/filesystems, network filesystems, disk partitioning, iSCSI, and SCSI.</p> <h2>METHODS</h2>
<dl> 
<dt>my $name = $dev-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the device</dd> 
<dt>my $parentname = $dev-&gt;<b>get_parent()</b></dt> 
<dd>Returns a string with a locally unique name of the parent of the device, or undef if there is no parent</dd> 
<dt>my $xml = $dev-&gt;get_xml_description($flags=0)</dt> 
<dd>Returns an XML document containing a complete description of the node device's configuration. The optional $flags parameter controls generation of the XML document, defaulting to 0 if omitted. It can be one or more of the XML DUMP constants listed later in this document.</dd> 
<dt>$dev-&gt;<b>reattach()</b></dt> 
<dd>Rebind the node device to the host OS device drivers.</dd> 
<dt>$dev-&gt;<b>dettach()</b></dt> 
<dd>Unbind the node device from the host OS device driver</dd> 
<dt>$dev-&gt;<b>reset()</b></dt> 
<dd>Reset the node device. The device must be unbound from the host OS drivers for this to work</dd> 
<dt>$dev-&gt;create($flags=0)</dt> 
<dd>Start a node device whose configuration was previously defined using the &quot;define_node_device&quot; method in Sys::Virt. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$dev-&gt;undefine($flags=0)</dt> 
<dd>Delete a node device whose configuration was previously defined using the &quot;define_node_device&quot; method in Sys::Virt. The $flags parameter is currently unused and defaults to zero.</dd> 
<dt>$flag = $dev-&gt;<b>get_autostart()</b>;</dt> 
<dd>Return a true value if the node device is configured to automatically start upon boot. Return false, otherwise</dd> 
<dt>$dev-&gt;set_autostart($flag)</dt> 
<dd>Set the state of the autostart flag, which determines whether the node device will automatically start upon boot of the host OS.</dd> 
<dt>$dev-&gt;<b>is_active()</b></dt> 
<dd>Returns a true value if the node device is currently running</dd> 
<dt>$dev-&gt;<b>is_persistent()</b></dt> 
<dd>Returns a true value if the node device has a persistent configuration file defined</dd> 
<dt>$dev-&gt;<b>destroy()</b></dt> 
<dd>Destroy the virtual device releasing any OS resources associated with it.</dd> 
<dt>my @caps = $dev-&gt;<b>list_capabilities()</b></dt> 
<dd>Return a list of all capabilities in the device.</dd> 
<dt>$dev-&gt;update($xml, $flags=0)</dt> 
<dd>Update the definition of an existing node device with $xml. The $flags parameter can be use to control which config is affected (see XML UPDATE FLAGS) and defaults to zero (affect current state of the node device).</dd>
</dl> <h2>CONSTANTS</h2>
<p>This section documents constants that are used with various APIs described above</p> <h3>LIST FILTERING</h3>
<p>The following constants are used to filter object lists</p>
<dl> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_NET</dt> 
<dd>Include devices with the network capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_PCI_DEV</dt> 
<dd>Include devices with the PCI device capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_SCSI</dt> 
<dd>Include devices with the SCSI capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_SCSI_HOST</dt> 
<dd>Include devices with the SCSI host capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_SCSI_TARGET</dt> 
<dd>Include devices with the SCSI target capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_STORAGE</dt> 
<dd>Include devices with the storage capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_SYSTEM</dt> 
<dd>Include devices with the system capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_USB_DEV</dt> 
<dd>Include devices with the USB device capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_USB_INTERFACE</dt> 
<dd>Include devices with the USB interface capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_FC_HOST</dt> 
<dd>Include devices with the fibre channel host capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_VPORTS</dt> 
<dd>Include devices with the NPIV vport capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_SCSI_GENERIC</dt> 
<dd>Include devices with the SCSI generic capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_DRM</dt> 
<dd>Include devices with the DRM capability</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_MDEV</dt> 
<dd>Include mediated devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_MDEV_TYPES</dt> 
<dd>Include devices capable of mediated devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_CCW_DEV</dt> 
<dd>Include CCW devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_CSS_DEV</dt> 
<dd>Include CSS devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_VDPA</dt> 
<dd>Include VDPA devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_AP_CARD</dt> 
<dd>Include s390 AP card devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_AP_MATRIX</dt> 
<dd>Include s390 AP matrix devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_AP_QUEUE</dt> 
<dd>Include s390 AP queue devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_VPD</dt> 
<dd>Include PCI devices with VPD</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_CCWGROUP_DEV</dt> 
<dd>Include s390 CCW group devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_CAP_CCWGROUP_MEMBER</dt> 
<dd>Include s390 CCW group members</dd> 
<dt>Sys::Virt::NodeDevice::LIST_ACTIVE</dt> 
<dd>Include active devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_INACTIVE</dt> 
<dd>Include inactive devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_PERSISTENT</dt> 
<dd>Include persistent devices</dd> 
<dt>Sys::Virt::NodeDevice::LIST_TRANSIENT</dt> 
<dd>Include transient devices</dd>
</dl> <h3>EVENT ID CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::NodeDevice::EVENT_ID_LIFECYCLE</dt> 
<dd>Node device lifecycle events</dd> 
<dt>Sys::Virt::NodeDevice::EVENT_ID_UPDATE</dt> 
<dd>Node device config update events</dd>
</dl> <h3>LIFECYCLE CHANGE EVENTS</h3>
<p>The following constants allow node device lifecycle change events to be interpreted. The events contain both a state change, and a reason though the reason is currently unused.</p>
<dl> 
<dt>Sys::Virt::NodeDevice::EVENT_CREATED</dt> 
<dd>Indicates that a device was created</dd> 
<dt>Sys::Virt::NodeDevice::EVENT_DELETED</dt> 
<dd>Indicates that a device has been deleted</dd> 
<dt>Sys::Virt::NodeDevice::EVENT_DEFINED</dt> 
<dd>Indicates that a device configuration has been created</dd> 
<dt>Sys::Virt::NodeDevice::EVENT_UNDEFINED</dt> 
<dd>Indicates that a device configuration has been deleted</dd>
</dl> <h3>NODE DEVICE CREATION</h3>
<dl> 
<dt>Sys::Virt::NodeDevice::CREATE_XML_VALIDATE</dt> 
<dd>Validate the XML document against schema</dd>
</dl> <h3>NODE DEVICE DEFINE</h3>
<dl> 
<dt>Sys::Virt::NodeDevice::DEFINE_XML_VALIDATE</dt> 
<dd>Validate the XML document against schema</dd>
</dl> <h3>NODE DEVICE UPDATE</h3>
<dl> 
<dt>Sys::Virt::NodeDevice::UPDATE_AFFECT_CURRENT</dt> 
<dd>Affect live if node device is active, config if it's not active</dd> 
<dt>Sys::Virt::NodeDevice::UPDATE_AFFECT_LIVE</dt> 
<dd>Affect live state of node device only</dd> 
<dt>Sys::Virt::NodeDevice::UPDATE_AFFECT_CONFIG</dt> 
<dd>Affect persistent config only</dd>
</dl> <h3>XML DUMP OPTIONS</h3>
<p>The following constants are used to control the information included in the XML configuration dump</p>
<dl> 
<dt>Sys::Virt::NodeDevice::XML_INACTIVE</dt> 
<dd>Report the persistent inactive configuration for the node device.</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2009 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
