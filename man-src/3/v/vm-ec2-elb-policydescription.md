---
title: "VM::EC2::ELB::PolicyDescription(3)"
name: "vm-ec2-elb-policydescription"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-policydescription/"
description: "VM::EC2::ELB::PolicyDescription – Load Balancer Policy"
---

<p>VM::EC2::ELB::PolicyDescription – Load Balancer Policy</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2     = VM::EC2-&gt;new(...);
 my $lb      = $ec2-&gt;describe_load_balancers(-load_balancer_name=&gt;'my-lb');
 my @policy  = $lb-&gt;describe_policies;
 foreach (@policy) {
     print $_-&gt;PolicyName," : ",$_-&gt;PolicyTypeName,"\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the result of a DescribeLoadBalancerPolicies ELB API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> PolicyName                   -- The policy name
 PolicyTypeName               -- A L&lt;VM::EC2::ELB::PolicyTypeDescription&gt; object
 PolicyAttributeDescriptions  -- A series of L&lt;VM::EC2::ELB::PolicyAttribute&gt;
                                 objects
 policy_attributes            -- Alias for PolicyAttributeDescriptions
</pre> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Policy Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB VM::EC2::ELB::Policies VM::EC2::ELB::PolicyAttribute VM::EC2::ELB::PolicyTypeDescription</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
