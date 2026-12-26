---

title: "virt-xml-validate(1)"
name: "virt-xml-validate"
section: "1"
letter: "v"
url: "/docs/linux/man/1-virt-xml-validate/"
description: "virt-xml-validate – validate libvirt XML files against a schema"
---

<p>virt-xml-validate - validate libvirt XML files against a schema</p> <h2>SYNOPSIS</h2>
<p>virt-xml-validate XML-FILE [SCHEMA-NAME]</p><p>virt-xml-validate OPTION</p><h2>DESCRIPTION</h2>
<p>Validates a libvirt XML for compliance with the published schema. The first compulsory argument is the path to the XML file to be validated. The optional second argument is the name of the schema to validate against. If omitted, the schema name will be inferred from the name of the root element in the XML document.</p>
<p>Valid schema names currently include</p> <dl> 
<dt>•</dt> 
<dd><b>cpu</b></dd>
</dl><p>The schema for the XML format of cpu</p> <dl> 
<dt>•</dt> 
<dd><b>domainsnapshot</b></dd>
</dl><p>The schema for the XML format used by domain snapshot configuration</p> <dl> 
<dt>•</dt> 
<dd><b>domaincheckpoint</b></dd>
</dl><p>The schema for the XML format used by domain checkpoint configuration</p> <dl> 
<dt>•</dt> 
<dd><b>domainbackup</b></dd>
</dl><p>The schema for the XML format used by domain backup configuration</p> <dl> 
<dt>•</dt> 
<dd><b>domaincaps</b></dd>
</dl><p>The schema for the XML format of domain capabilities</p> <dl> 
<dt>•</dt> 
<dd><b>domain</b></dd>
</dl><p>The schema for the XML format used by guest domains configuration</p> <dl> 
<dt>•</dt> 
<dd><b>networkport</b></dd>
</dl><p>The schema for the XML format used by network port configuration</p> <dl> 
<dt>•</dt> 
<dd><b>network</b></dd>
</dl><p>The schema for the XML format used by virtual network configuration</p> <dl> 
<dt>•</dt> 
<dd><b>storagepoolcaps</b></dd>
</dl><p>The schema for the XML format of storage pool capabilities</p> <dl> 
<dt>•</dt> 
<dd><b>storagepool</b></dd>
</dl><p>The schema for the XML format used by storage pool configuration</p> <dl> 
<dt>•</dt> 
<dd><b>storagevol</b></dd>
</dl><p>The schema for the XML format used by storage volume descriptions</p> <dl> 
<dt>•</dt> 
<dd><b>nodedev</b></dd>
</dl><p>The schema for the XML format used by node device descriptions</p> <dl> 
<dt>•</dt> 
<dd><b>capability</b></dd>
</dl><p>The schema for the XML format used to declare driver capabilities</p> <dl> 
<dt>•</dt> 
<dd><b>nwfilter</b></dd>
</dl><p>The schema for the XML format used by network traffic filters</p> <dl> 
<dt>•</dt> 
<dd><b>nwfilterbinding</b></dd>
</dl><p>The schema for XML format used by network filter bindings.</p> <dl> 
<dt>•</dt> 
<dd><b>secret</b></dd>
</dl><p>The schema for the XML format used by secrets descriptions</p> <dl> 
<dt>•</dt> 
<dd><b>interface</b></dd>
</dl><p>The schema for the XML format used by physical host interfaces</p> <h2>OPTIONS</h2>
<p><b>-h</b>, <b>--help</b></p>
<p>Display command line help usage then exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version information then exit.</p> <h2>EXIT STATUS</h2>
<p>Upon successful validation, an exit status of 0 will be set. Upon failure a non-zero status will be set.</p> <h2>AUTHOR</h2>
<p>Daniel P. Berrangé</p> <h2>BUGS</h2>
<p>Please report all bugs you discover. This should be done via either:</p> <dl> 
<dt>1.</dt> 
<dd>the mailing list <p>&lt;https://libvirt.org/contact.html&gt;</p> </dd> 
<dt>2.</dt> 
<dd>the bug tracker <p>&lt;https://libvirt.org/bugs.html&gt;</p> </dd>
</dl><p>Alternatively, you may report bugs to your software distributor / vendor.</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2013 by Red Hat, Inc. Copyright (C) 2009 by Daniel P. Berrangé</p> <h2>LICENSE</h2>
<p><b>virt-xml-validate</b> is distributed under the terms of the GNU GPL v2+. This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-virsh/">virsh</a>(1), online XML format descriptions &lt;https://libvirt.org/format.html&gt;, &lt;https://libvirt.org/&gt;</p>
