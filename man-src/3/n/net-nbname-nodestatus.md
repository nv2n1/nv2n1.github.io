---
title: "Net::NBName::NodeStatus(3)"
name: "net-nbname-nodestatus"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nbname-nodestatus/"
description: "Net::NBName::NodeStatus – NetBIOS Node Status Response"
---

<p>Net::NBName::NodeStatus – NetBIOS Node Status Response</p> <h2>DESCRIPTION</h2>
<p>Net::NBName::NodeStatus represents a decoded NetBIOS node status response.</p> <h2>METHODS</h2>
<dl> 
<dt>$ns-&gt;names</dt> 
<dd>Returns a list of NetBIOS names registered on the responding host. These are returned as a list of &quot;Net::NBName::NodeStatus::RR&quot; objects.</dd> 
<dt>$ns-&gt;mac_address</dt> 
<dd>Returns the MAC address of the responding host. Not all systems will respond with the correct MAC address, although all Windows-based systems did during testing.</dd> 
<dt>$ns-&gt;as_string</dt> 
<dd>Returns the object's string representation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::NBName</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004 James Macfarlane. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
