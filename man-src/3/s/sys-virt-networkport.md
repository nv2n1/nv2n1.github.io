---
title: "Sys::Virt::NetworkPort(3)"
name: "sys-virt-networkport"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sys-virt-networkport/"
description: "Sys::Virt::NetworkPort – Represent & manage a libvirt virtual network port"
---

<p>Sys::Virt::NetworkPort – Represent &amp; manage a libvirt virtual network port</p> <h2>DESCRIPTION</h2>
<p>The &quot;Sys::Virt::NetworkPort&quot; module represents a port in a virtual network.</p> <h2>METHODS</h2>
<dl> 
<dt>my $uuid = $port-&gt;<b>get_uuid()</b></dt> 
<dd>Returns a 16 byte long string containing the raw globally unique identifier (UUID) for the network port.</dd> 
<dt>my $uuid = $port-&gt;<b>get_uuid_string()</b></dt> 
<dd>Returns a printable string representation of the raw UUID, in the format 'XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX'.</dd> 
<dt>my $xml = $port-&gt;<b>get_xml_description()</b></dt> 
<dd>Returns an XML document containing a complete description of the network port's configuration</dd> 
<dt>$port-&gt;<b>delete()</b></dt> 
<dd>Delete the network port from the managed network.</dd> 
<dt>my $params = $port-&gt;get_parameters($flags=0);</dt> 
<dd>Get tunable parameters associated with the network port. The $flags parameter is currently unused and defaults to zero. The returned $params is a hash reference whose keys are one or more of the following constants:</dd>
</dl> <dl> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_IN_AVERAGE</dt> 
<dd>The average inbound bandwidth</dd> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_IN_BURST</dt> 
<dd>The burstable inbound bandwidth</dd> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_IN_FLOOR</dt> 
<dd>The minimum inbound bandwidth</dd> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_IN_PEAK</dt> 
<dd>The peak inbound bandwidth</dd> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_OUT_AVERAGE</dt> 
<dd>The average outbound bandwidth</dd> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_OUT_BURST</dt> 
<dd>The burstable outbound bandwidth</dd> 
<dt>Sys::Virt::NetworkPort::BANDWIDTH_OUT_PEAK</dt> 
<dd>The peak outbound bandwidth</dd>
</dl> 
<dl> 
<dt>$port-&gt;set_parameters($params, $flags=0);</dt> 
<dd>Set tunable parameters associated with the network port. The $flags parameter is currently unused and defaults to zero. The $params parameter is a hash reference whose keys are one or more of the constants listed for &quot;get_parameters&quot;.</dd>
</dl> <h3>NETWORK PORT CREATION CONSTANTS</h3>
<p>When creating network ports zero or more of the following constants may be used</p>
<dl> 
<dt>Sys::Virt::NetworkPort::CREATE_RECLAIM</dt> 
<dd>Providing configuration reclaiming a pre-existing network port.</dd> 
<dt>Sys::Virt::NetworkPort::CREATE_VALIDATE</dt> 
<dd>Validate the XML document against the XML schema</dd>
</dl> <h2>AUTHORS</h2>
<p>Daniel P. Berrange &lt;berrange@redhat.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2019 Red Hat</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of either the GNU General Public License as published by the Free Software Foundation (either version 2 of the License, or at your option any later version), or, the Artistic License, as specified in the Perl README file.</p> <h2>SEE ALSO</h2>
<p>Sys::Virt, Sys::Virt::Network, Sys::Virt::Error, &quot;http://libvirt.org&quot;</p>
