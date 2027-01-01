---
title: "Net::NBName::NameQuery(3)"
name: "net-nbname-namequery"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nbname-namequery/"
description: "Net::NBName::NameQuery – NetBIOS Name Query Response"
---

<p>Net::NBName::NameQuery – NetBIOS Name Query Response</p> <h2>DESCRIPTION</h2>
<p>Net::NBName::NameQuery represents a decoded NetBIOS name query response.</p> <h2>METHODS</h2>
<dl> 
<dt>$nq-&gt;addresses</dt> 
<dd>Returns a list of ip addresses returned for the queried name. These are returned as a list of &quot;Net::NBName::NameQuery::RR&quot; records. <p>Most name queries will only return one ip address, but you will get multiple ip addresses returned for names registered by multihomed hosts or for group name queries.</p> </dd> 
<dt>$nq-&gt;ttl</dt> 
<dd>Time to live. This is the lifespan of the name registration.</dd> 
<dt>$nq-&gt;RA</dt> 
<dd>Recursion available. This flag is typically set if the responding host is an NBNS server, and can be used to determine if it was an NBNS server that responded.</dd> 
<dt>$nq-&gt;as_string</dt> 
<dd>Returns the object's string representation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::NBName</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004 James Macfarlane. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
