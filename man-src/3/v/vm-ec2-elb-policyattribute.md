---
title: "VM::EC2::ELB::PolicyAttribute(3)"
name: "vm-ec2-elb-policyattribute"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-policyattribute/"
description: "VM::EC2::ELB::PolicyAttribute – Elastic Load Balancer Policy Attribute"
---

<p>VM::EC2::ELB::PolicyAttribute – Elastic Load Balancer Policy Attribute</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2       = VM::EC2-&gt;new(...);
 my @policies  = $ec2-&gt;describe_load_balancer_policies(-load_balancer_name=&gt;'my-lb');
 foreach my $p (@policies) {
     my @attr = $p-&gt;policy_attributes;
     foreach (@attr) {
        print $_,"\n";
     }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the ELB PolicyAttribute data type, which is part of the result of a DescribeLoadBalancerPolicies API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> AttributeName  -- Policy Attribute Name
 AttributeValue -- Policy Attribute Value
</pre> <h2>STRING OVERLOADING</h2>
<p>In string context, the object will return an attribute name=value pair.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB VM::EC2::ELB::Policies</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
