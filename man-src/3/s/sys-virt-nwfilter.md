---
title: "Sys::Virt::NWFilter(3)"
name: "sys-virt-nwfilter"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-nwfilter/"
description: "Sys::Virt::NWFilter – Represent & manage a libvirt virtual network"
---

<p>Sys::Virt::NWFilter – Represent &amp; manage a libvirt virtual network</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::NWFilter&quot; module represents a virtual network managed by the virtual machine monitor.</p> <h2>METHODS</h2>
<dl> 
<dt>my $uuid = $filter-&gt;<b>get_uuid()</b></dt> 
<dd>Returns a 16 byte long string containing the raw globally unique identifier (UUID) for the network.</dd> 
<dt>my $uuid = $filter-&gt;<b>get_uuid_string()</b></dt> 
<dd>Returns a printable string representation of the raw UUID, in the format 'XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX'.</dd> 
<dt>my $name = $filter-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the network</dd> 
<dt>my $xml = $filter-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the network's configuration</dd> 
<dt>$filter-&gt;<b>undefine()</b></dt> 
<dd>Remove the configuration associated with a network filter previously defined with the &quot;define_nwfilter&quot; method in Sys::Virt.</dd>
</dl> <h2>CONSTANTS</h2>
<p>This section documents constants that are used with various APIs described above</p> <h3>NWFILTER DEFINE</h3>
<p>The following constants can be used to control the behaviour of network filter define operations</p>
<dl> 
<dt>Sys::Virt::NWFilter::DEFINE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
