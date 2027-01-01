---
title: "Sys::Virt::Secret(3)"
name: "sys-virt-secret"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-secret/"
description: "Sys::Virt::Secret – Represent & manage a libvirt secret"
---

<p>Sys::Virt::Secret – Represent &amp; manage a libvirt secret</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Secret&quot; module represents a secret managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $uuid = $sec-&gt;<b>get_uuid()</b></dt> 
<dd>Returns a 16 byte long string containing the raw globally unique identifier (UUID) for the secret.</dd> 
<dt>my $uuid = $sec-&gt;<b>get_uuid_string()</b></dt> 
<dd>Returns a printable string representation of the raw UUID, in the format 'XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX'.</dd> 
<dt>my $type = $sec-&gt;<b>get_usage_type()</b></dt> 
<dd>Returns the usage type of this secret. The usage type determines the format of the unique identifier for this secret.</dd> 
<dt>my $id = $sec-&gt;<b>get_usage_id()</b></dt> 
<dd>Returns the identifier of the object with which the secret is to be used. For secrets with a usage type of volume, the identifier is the fully qualified path.</dd> 
<dt>my $xml = $sec-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the secret's configuration</dd> 
<dt>$sec-&gt;<b>undefine()</b></dt> 
<dd>Remove the configuration associated with a secret previously defined with the &quot;define_secret&quot; method in Sys::Virt.</dd> 
<dt>$bytes = $sec-&gt;<b>get_value()</b></dt> 
<dd>Returns the raw bytes for the value of this secret, or undef if there is no value stored with the secret.</dd> 
<dt>$sec-&gt;set_value($bytes)</dt> 
<dd>Sets the value for the secret to be $bytes.</dd>
</dl> <h2>CONSTANTS</h2>
<p>This section documents constants that are used with various APIs described above</p> <h3>SECRET USAGE TYPE</h3>
<p>The following constants refer to the different usage types</p>
<dl> 
<dt>Sys::Virt::Secret::USAGE_TYPE_NONE</dt> 
<dd>The constant for secrets which are not assigned for use with a particular object</dd> 
<dt>Sys::Virt::Secret::USAGE_TYPE_VOLUME</dt> 
<dd>The constant for secrets which are to be used for storage volume encryption. The usage ID for secrets will refer to the fully qualified volume path.</dd> 
<dt>Sys::Virt::Secret::USAGE_TYPE_CEPH</dt> 
<dd>The constant for secrets which are to be used for authenticating to CEPH storage volumes. The usage ID for secrets will refer to the server name.</dd> 
<dt>Sys::Virt::Secret::USAGE_TYPE_ISCSI</dt> 
<dd>The constant for secrets which are to be used for authenticating to iSCSI storage volumes. The usage ID for secrets will refer to the server name.</dd> 
<dt>Sys::Virt::Secret::USAGE_TYPE_TLS</dt> 
<dd>The constant for secrets which are to be used for authenticating for the TLS environment. The usage ID for the secret can be any name. The UUID for the secret will be used by the hypervisor to fetch the secret value.</dd> 
<dt>Sys::Virt::Secret::USAGE_TYPE_VTPM</dt> 
<dd>The constant for secrets which are to be used for encrypting virtual TPM state. The usage ID for the secret will refer to the TPM path. The UUID for the secret will be used by the hypervisor to fetch the secret value.</dd>
</dl> <h3>LIST FILTERING</h3>
<p>The following constants are used to filter object lists</p>
<dl> 
<dt>Sys::Virt::Secret::LIST_EPHEMERAL</dt> 
<dd>Include any secrets marked as ephemeral</dd> 
<dt>Sys::Virt::Secret::LIST_NO_EPHEMERAL</dt> 
<dd>Include any secrets not marked as ephemeral</dd> 
<dt>Sys::Virt::Secret::LIST_PRIVATE</dt> 
<dd>Include any secrets marked as private</dd> 
<dt>Sys::Virt::Secret::LIST_NO_PRIVATE</dt> 
<dd>Include any secrets not marked as private</dd>
</dl> <h3>SECRET DEFINE</h3>
<p>The following constants can be used to control the behaviour of secret define operations</p>
<dl> 
<dt>Sys::Virt::Secret::DEFINE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h3>EVENT ID CONSTANTS</h3>
<dl> 
<dt>Sys::Virt::Secret::EVENT_ID_LIFECYCLE</dt> 
<dd>Secret lifecycle events</dd> 
<dt>Sys::Virt::Secret::EVENT_ID_VALUE_CHANGED</dt> 
<dd>Secret value change events</dd>
</dl> <h3>LIFECYCLE CHANGE EVENTS</h3>
<p>The following constants allow secret lifecycle change events to be interpreted. The events contain both a state change, and a reason though the reason is currently unused.</p>
<dl> 
<dt>Sys::Virt::Secret::EVENT_DEFINED</dt> 
<dd>Indicates that a persistent configuration has been defined for the secret.</dd> 
<dt>Sys::Virt::Secret::EVENT_UNDEFINED</dt> 
<dd>The persistent configuration has gone away</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
