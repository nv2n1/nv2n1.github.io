---
title: "Sys::Virt::Interface(3)"
name: "sys-virt-interface"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-interface/"
description: "Sys::Virt::Interface – Represent & manage a libvirt host network interface"
---

<p>Sys::Virt::Interface – Represent &amp; manage a libvirt host network interface</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::Interface&quot; module represents a host network interface allowing configuration of IP addresses, bonding, vlans and bridges.</p> <h2>METHODS</h2>
<dl> 
<dt>my $name = $iface-&gt;<b>get_name()</b></dt> 
<dd>Returns a string with a locally unique name of the network</dd> 
<dt>$iface-&gt;<b>is_active()</b></dt> 
<dd>Returns a true value if the interface is currently running</dd> 
<dt>my $name = $iface-&gt;<b>get_mac()</b></dt> 
<dd>Returns a string with the hardware MAC address of the interface</dd> 
<dt>my $xml = $iface-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the network's configuration</dd> 
<dt>$iface-&gt;<b>create()</b></dt> 
<dd>Start a network whose configuration was previously defined using the &quot;define_network&quot; method in Sys::Virt.</dd> 
<dt>$iface-&gt;<b>undefine()</b></dt> 
<dd>Remove the configuration associated with a network previously defined with the &quot;define_network&quot; method in Sys::Virt. If the network is running, you probably want to use the &quot;shutdown&quot; or &quot;destroy&quot; methods instead.</dd> 
<dt>$iface-&gt;<b>destroy()</b></dt> 
<dd>Immediately terminate the machine, and remove it from the virtual machine monitor. The $iface handle is invalid after this call completes and should not be used again.</dd>
</dl> <h2>CONSTANTS</h2>
<p>This section documents constants that are used with various APIs described above</p> <h3>LIST FILTERING</h3>
<p>The following constants are used to filter object lists</p>
<dl> 
<dt>Sys::Virt::Interface::LIST_ACTIVE</dt> 
<dd>Include interfaces that are active</dd> 
<dt>Sys::Virt::Interface::LIST_INACTIVE</dt> 
<dd>Include interfaces that are not active</dd>
</dl> <h3>INTERFACE DEFINE</h3>
<p>The following constants can be used to control the behaviour of interface define operations</p>
<dl> 
<dt>Sys::Virt::Interface::DEFINE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h3>XML CONSTANTS</h3>
<p>The following constants are used when querying XML</p>
<dl> 
<dt>Sys::Virt::Interface::XML_INACTIVE</dt> 
<dd>Request the inactive XML, instead of the current possibly live config.</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2006-2009 Red Hat Copyright (C) 2006-2007 Daniel P. Berrange</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
