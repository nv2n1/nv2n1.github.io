---
title: "VM::EC2::VPC::NetworkAcl::Entry(3)"
name: "vm-ec2-vpc-networkacl-entry"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-networkacl-entry/"
description: "VM::EC2::VPC::NetworkAcl::Entry – VPC Network ACL entry"
---

<p>VM::EC2::VPC::NetworkAcl::Entry – VPC Network ACL entry</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
 my $ec2      = VM::EC2-&gt;new(...);
 my $acl      = $ec2-&gt;describe_network_acls(-network_acl_id=&gt;'acl-12345678');
 my @entries  = $acl-&gt;entries;
 # print outgoing icmp rules
 for my $e (@entries) {
     if ($e-&gt;egress &amp;&amp; $e-&gt;protocol == 1) {  # icmp = 1
         print $e-&gt;ruleNumber,"\n",
               $e-&gt;ruleAction,"\n",
               $e-&gt;cidrBlock,"\n",
               $e-&gt;icmpType,"\n",
               $e-&gt;icmpCode,"\n";
     }
 }
 # print incoming tcp rules
 for my $e (@entries) {
     if (! $e-&gt;egress &amp;&amp; $e-&gt;protocol == 6) {  # tcp = 6
         print $e-&gt;ruleNumber,"\n",
               $e-&gt;ruleAction,"\n",
               $e-&gt;cidrBlock,"\n",
               $e-&gt;port_from,'-',$e-&gt;port_to,"\n";
     }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC network ACL entry</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> ruleNumber     -- Specific rule number for the entry. ACL entries are
                   processed in ascending order by rule number.
 protocol       -- Protocol. A value of -1 means all protocols.
                   See: http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xml
                   for a list of protocol numbers.
 ruleAction     -- Whether to allow or deny the traffic that matches the
                   rule.  Valid values:  allow | deny
 egress         -- Boolean flag to indicate an egress rule (rule is
                   applied to traffic leaving the subnet). Value of true
                   indicates egress.
 cidrBlock      -- The network range to allow or deny, in CIDR notation.
 icmpType       -- For the ICMP protocol, this is the ICMP type
 icmpCode       -- For the ICMP protocol, this is the ICMP code.
 portRangeFrom  -- For the TCP or UDP protocols, the starting range of ports the
                   rule applies to.
 portRangeTo    -- For the TCP or UDP protocols, the ending range of ports the
                   rule applies to.
 port_from      -- Alias for portRangeFrom
 port_to        -- Alias for portRangeTo
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the rule number</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC VM::EC2::VPC::NetworkAcl</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
