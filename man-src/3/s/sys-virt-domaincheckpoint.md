---
title: "Sys::Virt::DomainCheckpoint(3)"
name: "sys-virt-domaincheckpoint"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-domaincheckpoint/"
description: "Sys::Virt::DomainCheckpoint – Represent & manage a libvirt guest domain checkpoint"
---

<p>Sys::Virt::DomainCheckpoint – Represent &amp; manage a libvirt guest domain checkpoint</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::DomainCheckpoint&quot; module represents a guest domain checkpoint managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $str = $domchkp-&gt;<b>get_name()</b></dt> 
<dd>Return the name of the checkpoint</dd> 
<dt>my $xml = $domchkp-&gt;get_xml_description($flags)</dt> 
<dd>Returns an XML document containing a complete description of the domain checkpoints' configuration. The $flags parameter accepts the following constants</dd>
</dl> <dl> 
<dt>Sys::Virt::DomainCheckpoint::XML_SECURE</dt> 
<dd>Include security sensitive information in the XML dump, such as passwords.</dd> 
<dt>Sys::Virt::DomainCheckpoint::XML_SIZE</dt> 
<dd>Include dynamic per-&lt;disk&gt; size information</dd> 
<dt>Sys::Virt::DomainCheckpoint::XML_NO_DOMAIN</dt> 
<dd>Suppress &lt;domain&gt; sub-element</dd>
</dl> 
<dl> 
<dt>$domchkp-&gt;delete($flags)</dt> 
<dd>Deletes this checkpoint object &amp; its data. The optional $flags parameter controls what should be deleted via the &quot;Sys::Virt::DomainCheckpoint::DELETE_*&quot; constants.</dd> 
<dt>$parentchkp = $domchkp-&gt;<b>get_parent()</b>;</dt> 
<dd>Return the parent of the checkpoint, if any</dd> 
<dt>my @checkpoints = $domchkp-&gt;list_all_children($flags)</dt> 
<dd>Return a list of all domain checkpoints that are children of this checkpoint. The elements in the returned list are instances of the Sys::Virt::DomainCheckpoint class. The $flags parameter can be used to filter the list of return domain checkpoints.</dd>
</dl> <h2>CONSTANTS</h2> <h3>CHECKPOINT CREATION</h3>
<p>The following constants are useful when creating checkpoints</p>
<dl> 
<dt>Sys::Virt::DomainCheckpoint::CREATE_REDEFINE</dt> 
<dd>Replace/set the metadata with the checkpoint</dd> 
<dt>Sys::Virt::DomainCheckpoint::CREATE_QUIESCE</dt> 
<dd>Quiesce the guest disks while taking the checkpoint</dd> 
<dt>Sys::Virt::DomainCheckpoint::CREATE_REDEFINE_VALIDATE</dt> 
<dd>Validate disk data state</dd>
</dl> <h3>CHECKPOINT DELETION</h3>
<p>The following constants are useful when deleting checkpoints</p>
<dl> 
<dt>Sys::Virt::DomainCheckpoint::DELETE_CHILDREN</dt> 
<dd>Recursively delete any child checkpoints</dd> 
<dt>Sys::Virt::DomainCheckpoint::DELETE_CHILDREN_ONLY</dt> 
<dd>Only delete the child checkpoints</dd> 
<dt>Sys::Virt::DomainCheckpoint::DELETE_METADATA_ONLY</dt> 
<dd>Only delete the checkpoint metadata</dd>
</dl> <h3>CHECKPOINT LIST</h3>
<p>The following constants are useful when listing checkpoints</p>
<dl> 
<dt>Sys::Virt::DomainCheckpoint::LIST_ROOTS</dt> 
<dd>Only list checkpoints which are root nodes in the tree</dd> 
<dt>Sys::Virt::DomainCheckpoint::LIST_DESCENDANTS</dt> 
<dd>Only list checkpoints which are descendants of the current checkpoint</dd> 
<dt>Sys::Virt::DomainCheckpoint::LIST_LEAVES</dt> 
<dd>Only list leaf nodes in the checkpoint tree</dd> 
<dt>Sys::Virt::DomainCheckpoint::LIST_NO_LEAVES</dt> 
<dd>Only list non-leaf nodes in the checkpoint tree</dd> 
<dt>Sys::Virt::DomainCheckpoint::LIST_TOPOLOGICAL</dt> 
<dd>Sort list in topological order w.r.t. to parent/child relationships.</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
