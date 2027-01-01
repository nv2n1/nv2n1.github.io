---
title: "Sys::Virt::DomainSnapshot(3)"
name: "sys-virt-domainsnapshot"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-domainsnapshot/"
description: "Sys::Virt::DomainSnapshot – Represent & manage a libvirt guest domain"
---

<p>Sys::Virt::DomainSnapshot – Represent &amp; manage a libvirt guest domain</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::DomainSnapshot&quot; module represents a guest domain managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $str = $domss-&gt;<b>get_name()</b></dt> 
<dd>Return the name of the snapshot</dd> 
<dt>my $xml = $domss-&gt;get_xml_description($flags)</dt> 
<dd>Returns an XML document containing a complete description of the domain snapshot's configuration. The $flags parameter accepts the following constants</dd>
</dl> <dl> 
<dt>Sys::Virt::DomainSnapshot::XML_SECURE</dt> 
<dd>Include security sensitive information in the XML dump, such as passwords.</dd>
</dl> 
<dl> 
<dt>$domss-&gt;delete($flags)</dt> 
<dd>Deletes this snapshot object &amp; its data. The optional $flags parameter controls what should be deleted via the &quot;Sys::Virt::DomainSnapshot::DELETE_*&quot; constants.</dd> 
<dt>$domss-&gt;revert_to($flags)</dt> 
<dd>Revert the domain to the state associated with this snapshot. The optional $flags control the state of the VM after the revert via the &quot;Sys::Virt::DomainSnapshot::REVERT_*&quot; constants.</dd> 
<dt>$parentss = $domss-&gt;<b>get_parent()</b>;</dt> 
<dd>Return the parent of the snapshot, if any</dd> 
<dt>$res = $domss-&gt;<b>is_current()</b></dt> 
<dd>Returns a true value if this is the current snapshot. False otherwise.</dd> 
<dt>$res = $domss-&gt;<b>has_metadata()</b></dt> 
<dd>Returns a true value if this snapshot has metadata associated with it.</dd> 
<dt>$count = $domss-&gt;<b>num_of_child_snapshots()</b></dt> 
<dd>Return the number of saved snapshots which are children of this snapshot</dd> 
<dt>@names = $domss-&gt;<b>list_child_snapshot_names()</b></dt> 
<dd>List the names of all saved snapshots which are children of this snapshot . The names can be used with the &quot;lookup_snapshot_by_name&quot;</dd> 
<dt>@snapshots = $domss-&gt;<b>list_child_snapshots()</b></dt> 
<dd>Return a list of all snapshots that are children of this snapshot. The elements in the returned list are instances of the Sys::Virt::DomainSnapshot class. This method requires O(n) RPC calls, so the &quot;list_all_children&quot; method is recommended as a more efficient alternative.</dd> 
<dt>my @snapshots = $domss-&gt;list_all_children($flags)</dt> 
<dd>Return a list of all domain snapshots that are children of this snapshot. The elements in the returned list are instances of the Sys::Virt::DomainSnapshot class. The $flags parameter can be used to filter the list of return domain snapshots.</dd>
</dl> <h2>CONSTANTS</h2> <h3>SNAPSHOT CREATION</h3>
<p>The following constants are useful when creating snapshots</p>
<dl> 
<dt>Sys::Virt::DomainSnapshot::CREATE_CURRENT</dt> 
<dd>Set the defined snapshot to be the current snapshot</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_DISK_ONLY</dt> 
<dd>Only snapshot the disk, not the memory state</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_HALT</dt> 
<dd>Stop the guest after creating the snapshot</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_NO_METADATA</dt> 
<dd>Do not save any metadata for the snapshot</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_REDEFINE</dt> 
<dd>Replace/set the metadata with the snapshot</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_QUIESCE</dt> 
<dd>Quiesce the guest disks while taking the snapshot</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_REUSE_EXT</dt> 
<dd>Reuse the existing snapshot data files (if any)</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_ATOMIC</dt> 
<dd>Create multiple disk snapshots atomically</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_LIVE</dt> 
<dd>Create snapshot while the guest is running</dd> 
<dt>Sys::Virt::DomainSnapshot::CREATE_VALIDATE</dt> 
<dd>Validate the XML document against the schema</dd>
</dl> <h3>SNAPSHOT DELETION</h3>
<p>The following constants are useful when deleting snapshots</p>
<dl> 
<dt>Sys::Virt::DomainSnapshot::DELETE_CHILDREN</dt> 
<dd>Recursively delete any child snapshots</dd> 
<dt>Sys::Virt::DomainSnapshot::DELETE_CHILDREN_ONLY</dt> 
<dd>Only delete the child snapshots</dd> 
<dt>Sys::Virt::DomainSnapshot::DELETE_METADATA_ONLY</dt> 
<dd>Only delete the snapshot metadata</dd>
</dl> <h3>SNAPSHOT LIST</h3>
<p>The following constants are useful when listing snapshots</p>
<dl> 
<dt>Sys::Virt::DomainSnapshot::LIST_METADATA</dt> 
<dd>Only list snapshots which have metadata</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_ROOTS</dt> 
<dd>Only list snapshots which are root nodes in the tree</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_DESCENDANTS</dt> 
<dd>Only list snapshots which are descendants of the current snapshot</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_LEAVES</dt> 
<dd>Only list leaf nodes in the snapshot tree</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_NO_LEAVES</dt> 
<dd>Only list non-leaf nodes in the snapshot tree</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_NO_METADATA</dt> 
<dd>Only list snapshots without metadata</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_ACTIVE</dt> 
<dd>Only list snapshots taken while the guest was running</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_INACTIVE</dt> 
<dd>Only list snapshots taken while the guest was inactive</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_EXTERNAL</dt> 
<dd>Only list snapshots stored in external disk images</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_INTERNAL</dt> 
<dd>Only list snapshots stored in internal disk images</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_DISK_ONLY</dt> 
<dd>Only list snapshots taken while the guest was running, which did not include memory state.</dd> 
<dt>Sys::Virt::DomainSnapshot::LIST_TOPOLOGICAL</dt> 
<dd>Sort list in topological order wrt to parent/child relationships.</dd>
</dl> <h3>SNAPSHOT REVERT</h3>
<p>The following constants are useful when reverting snapshots</p>
<dl> 
<dt>Sys::Virt::DomainSnapshot::REVERT_PAUSED</dt> 
<dd>Leave the guest CPUs paused after reverting to the snapshot state</dd> 
<dt>Sys::Virt::DomainSnapshot::REVERT_RUNNING</dt> 
<dd>Start the guest CPUs after reverting to the snapshot state</dd> 
<dt>Sys::Virt::DomainSnapshot::REVERT_FORCE</dt> 
<dd>Force the snapshot to revert, even if it is risky to do so</dd> 
<dt>Sys::Virt::DomainSnapshot::REVERT_RESET_NVRAM</dt> 
<dd>Reset the firmware NVRAM state from its original template</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
