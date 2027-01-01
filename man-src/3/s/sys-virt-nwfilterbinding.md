---
title: "Sys::Virt::NWFilterBinding(3)"
name: "sys-virt-nwfilterbinding"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-nwfilterbinding/"
description: "Sys::Virt::NWFilterBinding – Represent & manage a network filter binding"
---

<p>Sys::Virt::NWFilterBinding – Represent &amp; manage a network filter binding</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::NWFilterBinding&quot; module represents a binding between a network filter and a network port device.</p> <h2>METHODS</h2>
<dl> 
<dt>my $name = $binding-&gt;<b>get_port_dev()</b></dt> 
<dd>Returns a string with the name of the network port device that is bound to</dd> 
<dt>my $name = $binding-&gt;<b>get_filter_name()</b></dt> 
<dd>Returns a string with the name of the network filter that is bound to</dd> 
<dt>my $xml = $binding-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the network's configuration</dd> 
<dt>$binding-&gt;<b>delete()</b></dt> 
<dd>Unbind the network port device from the filter</dd>
</dl> <h3>NETWORK FILTER BINDING CREATION CONSTANTS</h3>
<p>When creating network filter bindings zero or more of the following constants may be used</p>
<dl> 
<dt>Sys::Virt::NWFilterBinding::CREATE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2018 Red Hat</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
