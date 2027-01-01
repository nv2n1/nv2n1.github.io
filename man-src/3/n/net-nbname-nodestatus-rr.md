---
title: "Net::NBName::NodeStatus::RR(3)"
name: "net-nbname-nodestatus-rr"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-nbname-nodestatus-rr/"
description: "Net::NBName::NodeStatus::RR – NetBIOS Node Status Response Resource Record"
---

<p>Net::NBName::NodeStatus::RR – NetBIOS Node Status Response Resource Record</p> <h2>DESCRIPTION</h2>
<p>Net::NBName::NodeStatus::RR represents a name table entry returned as part of a NetBIOS node status response.</p> <h2>METHODS</h2>
<dl> 
<dt>$rr-&gt;name</dt> 
<dd>Returns the registered name (a string of up to 15 characters).</dd> 
<dt>$rr-&gt;suffix</dt> 
<dd>The suffix of the registered name (the 16th character of the registered name). <p>Some common suffixes include:</p>  <pre>    0x00 Redirector
    0x00 Domain (Group)
    0x03 Messenger
    0x1B Domain Master Browser
    0x1C Domain Controllers (Special Group)
    0x1D Master Browser
    0x1E Browser Elections (Group)
    0x20 Server
    </pre> </dd> 
<dt>$rr-&gt;G</dt> 
<dd>Group flag. Indicates whether the name is a unique or a group name. It is returned as a string: either &quot;UNIQUE&quot; or &quot;GROUP&quot; will be returned. <p>For example, the following name types are UNIQUE:</p>  <pre>    0x00 Redirector
    0x03 Messenger
    0x1B Domain Master Browser
    0x1D Master Browser
    0x20 Server
    </pre> <p>And the following name types are GROUP:</p>  <pre>    0x00 Domain (Group)
    0x1C Domain Controllers (Special Group)
    0x1E Browser Elections (Group)
    </pre> </dd> 
<dt>$rr-&gt;ONT</dt> 
<dd>Owner Node Type flag. Indicates if the systems are B, P, H, or M-node. It will be returned as a string.</dd> 
<dt>$rr-&gt;DRG</dt> 
<dd>Deregistering flag. &quot;Deregistering&quot; will be returned if the name is not currently registered.</dd> 
<dt>$rr-&gt;ACT</dt> 
<dd>Active flag.</dd> 
<dt>$rr-&gt;CNF</dt> 
<dd>Conflict flag.</dd> 
<dt>$rr-&gt;PRM</dt> 
<dd>Permanent flag.</dd> 
<dt>$rr-&gt;as_string</dt> 
<dd>Returns the object's string representation.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Net::NBName, Net::NBName::NodeStatus</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2002, 2003, 2004 James Macfarlane. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
