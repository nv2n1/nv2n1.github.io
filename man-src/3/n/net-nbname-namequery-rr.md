---
title: "Net::NBName::NameQuery::RR(3)"
name: "net-nbname-namequery-rr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nbname-namequery-rr/"
description: "Net::NBName::NameQuery::RR – NetBIOS Name Query Response Resource Record"
---

<p>Net::NBName::NameQuery::RR – NetBIOS Name Query Response Resource Record</p> <h2>DESCRIPTION</h2>
<p>Net::NBName::NameQuery::RR represents an ip address entry returned as part of a NetBIOS name query response.</p> <h2>METHODS</h2>
<dl> 
<dt>$rr-&gt;address</dt> 
<dd>Returns the ip address as a dotted quad.</dd> 
<dt>$rr-&gt;G</dt> 
<dd>Group flag. Indicates whether the name is a unique or a group name. It is returned as a string: either &quot;UNIQUE&quot; or &quot;GROUP&quot; will be returned.</dd> 
<dt>$rr-&gt;ONT</dt> 
<dd>Owner Node Type flag. Indicates if the systems are B, P, H, or M-node. It will be returned as a string.</dd> 
<dt>$rr-&gt;as_string</dt> 
<dd>Returns the object's string representation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::NBName, Net::NBName::NameQuery</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004 James Macfarlane. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
