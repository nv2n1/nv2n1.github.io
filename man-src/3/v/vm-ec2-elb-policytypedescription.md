---
title: "VM::EC2::ELB::PolicyTypeDescription(3)"
name: "vm-ec2-elb-policytypedescription"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-policytypedescription/"
description: "VM::EC2::ELB::PolicyTypeDescription – Elastic Load Balancer Policy Type"
---

<p>VM::EC2::ELB::PolicyTypeDescription – Elastic Load Balancer Policy Type</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2          = VM::EC2-&gt;new(...);
 my @policy_types = $ec2-&gt;describe_load_balancer_policy_types;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to represent the PolicyTypeDescription data type, which is in the result of a DescribeLoadBalancerPolicyTypes ELB API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> PolicyTypeName                  -- The policy type name
 Description                     -- Description
 PolicyAttributeTypeDescriptions -- A series of L&lt;VM::EC2::ELB::PolicyAttributeType&gt;
                                    objects
 attribute_types                 -- Alias for PolicyAttributeTypeDescriptions
</pre> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Policy Type Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB VM::EC2::ELB::PolicyAttributeTypeDescription</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
