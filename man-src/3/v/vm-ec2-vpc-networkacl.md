---
title: "VM::EC2::VPC::NetworkAcl(3)"
name: "vm-ec2-vpc-networkacl"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-networkacl/"
description: "VM::EC2::VPC::NetworkAcl – Virtual Private Cloud network ACL"
---

<p>VM::EC2::VPC::NetworkAcl – Virtual Private Cloud network ACL</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2      = VM::EC2-&gt;new(...);
 my @acls     = $ec2-&gt;describe_network_acls(-network_acl_id=&gt;'acl-12345678');
  foreach my $acl (@acls) {
      my $vpc_id  = $acl-&gt;vpcId;
      my $default = $acl-&gt;default;
      my @entries = $acl-&gt;entries;
      my @assoc   = $acl-&gt;associations;
      ...
  }
 my $acl      = $ec2-&gt;create_network_acl_entry(...);</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC network ACL, and is returned by VM::EC2-&gt;<b>describe_network_acls()</b> and -&gt;<b>create_network_acl()</b></p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> networkAclId   -- The network ACL's ID.
 vpcId          -- The ID of the VPC the network ACL is in.
 default        -- Whether this is the default network ACL in the VPC.
 entrySet       -- A list of entries (rules) in the network ACL.
 associationSet -- A list of associations between the network ACL and
                   one or more subnets.
 tagSet         -- Tags assigned to the resource.
 associations   -- Alias for associationSet.
 entries        -- Alias for entrySet.
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>CONVENIENCE METHODS</h2> <h3>$success = $acl-&gt;create_entry(%args) =head2 $success = $acl-&gt;create_entry($acl_entry)</h3>
<p>Creates an entry (i.e., rule) in a network ACL with the rule number you specified. Each network ACL has a set of numbered ingress rules and a separate set of numbered egress rules. When determining whether a packet should be allowed in or out of a subnet associated with the ACL, Amazon VPC processes the entries in the ACL according to the rule numbers, in ascending order.</p>
<p>Arguments:</p>

<pre> -rule_number          -- Rule number to assign to the entry (e.g., 100).
                          ACL entries are processed in ascending order by
                          rule number.  Positive integer from 1 to 32766.
                          (Required)
 -protocol             -- The IP protocol the rule applies to. You can use
                          -1 to mean all protocols.  See
                          http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
                          for a list of protocol numbers. (Required)
 -rule_action          -- Indicates whether to allow or deny traffic that
                           matches the rule.  allow | deny (Required)
 -egress               -- Indicates whether this rule applies to egress
                          traffic from the subnet (true) or ingress traffic
                          to the subnet (false).  Default is false.
 -cidr_block           -- The CIDR range to allow or deny, in CIDR notation
                          (e.g., 172.16.0.0/24). (Required)
 -icmp_code            -- For the ICMP protocol, the ICMP code. You can use
                          -1 to specify all ICMP codes for the given ICMP
                          type.  Required if specifying 1 (ICMP) for protocol.
 -icmp_type            -- For the ICMP protocol, the ICMP type. You can use
                          -1 to specify all ICMP types.  Required if
                          specifying 1 (ICMP) for the protocol
 -port_from            -- The first port in the range.  Required if specifying
                          6 (TCP) or 17 (UDP) for the protocol.
 -port_to              -- The last port in the range.  Required if specifying
                          6 (TCP) or 17 (UDP) for the protocol.
</pre>
<p>Alternately, can pass an existing ACL entry object VM::EC2::VPC::NetworkAcl::Entry as the only argument for ease in copying entries from one ACL to another.</p>
<p>Returns true on successful creation.</p> <h3>$success = $acl-&gt;delete_entry(%args) =head2 $success = $acl-&gt;delete_entry($acl_entry)</h3>
<p>Deletes an ingress or egress entry (i.e., rule) from a network ACL.</p>
<p>Arguments:</p>

<pre> -network_acl_id       -- ID of the ACL where the entry will be created
 -rule_number          -- Rule number of the entry (e.g., 100).
</pre>
<p>Optional arguments:</p>

<pre> -egress    -- Whether the rule to delete is an egress rule (true) or ingress 
               rule (false).  Default is false.
</pre>
<p>Alternately, can pass an existing ACL entry object VM::EC2::VPC::NetworkAcl::Entry as the only argument to ease deletion of entries.</p>
<p>Returns true on successful deletion.</p> <h3>$success = replace_entry(%args) =head2 $success = replace_entry($acl_entry)</h3>
<p>Replaces an entry (i.e., rule) in a network ACL.</p>
<p>Arguments:</p>

<pre> -network_acl_id       -- ID of the ACL where the entry will be created
                          (Required)
 -rule_number          -- Rule number of the entry to replace. (Required)
 -protocol             -- The IP protocol the rule applies to. You can use
                          -1 to mean all protocols.  See
                          http://www.iana.org/assignments/protocol-numbers/protocol-numbers.xhtml
                          for a list of protocol numbers. (Required)
 -rule_action          -- Indicates whether to allow or deny traffic that
                           matches the rule.  allow | deny (Required)
 -egress               -- Indicates whether this rule applies to egress
                          traffic from the subnet (true) or ingress traffic
                          to the subnet (false).  Default is false.
 -cidr_block           -- The CIDR range to allow or deny, in CIDR notation
                          (e.g., 172.16.0.0/24). (Required)
 -icmp_code            -- For the ICMP protocol, the ICMP code. You can use
                          -1 to specify all ICMP codes for the given ICMP
                          type.  Required if specifying 1 (ICMP) for protocol.
 -icmp_type            -- For the ICMP protocol, the ICMP type. You can use
                          -1 to specify all ICMP types.  Required if
                          specifying 1 (ICMP) for the protocol
 -port_from            -- The first port in the range.  Required if specifying
                          6 (TCP) or 17 (UDP) for the protocol.
 -port_to              -- The last port in the range.  Only required if
                          specifying 6 (TCP) or 17 (UDP) for the protocol and
                          is a different port than -port_from.
</pre>
<p>Alternately, can pass an existing ACL entry object VM::EC2::VPC::NetworkAcl::Entry as the only argument for ease in replacing entries from one ACL to another. The rule number in the passed entry object must already exist in the ACL.</p>
<p>Returns true on successful replacement.</p> <h3>$association_id = $acl-&gt;associate($subnet_id)</h3>
<p>Associates the ACL with a subnet in the same VPC. Replaces whatever ACL the subnet was associated with previously.</p> <h3>$association_id = $acl-&gt;disassociate($subnet_id)</h3>
<p>Disassociates the ACL with a subnet in the same VPC. The subnet will then be associated with the default ACL.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the networkAclId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC VM::EC2::VPC::NetworkAcl::Entry VM::EC2::VPC::NetworkAcl::Association</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
