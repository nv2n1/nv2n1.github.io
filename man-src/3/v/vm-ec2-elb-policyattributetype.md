---
title: "VM::EC2::ELB::PolicyAttributeType(3)"
name: "vm-ec2-elb-policyattributetype"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-policyattributetype/"
description: "VM::EC2::ELB::PolicyAttributeType – Load Balancer Policy Attribute Type"
---

<p>VM::EC2::ELB::PolicyAttributeType – Load Balancer Policy Attribute Type</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2          = VM::EC2-&gt;new(...);
 my @policy_types = $ec2-&gt;describe_load_balancer_policy_types;
 foreach my $type (@policy_types) {
     print $type,': ',$type-&gt;Description,"\n";
     foreach ($type-&gt;attribute_types) {
         print $_-&gt;AttributeName,"\n ",
               $_-&gt;AttributeType,"\n ",
               $_-&gt;Cardinality,"\n ",
               $_-&gt;DefaultValue,"\n ",
               $_-&gt;Description,"\n ";
     }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the ELB PolicyAttributeTypeDescription data type.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> AttributeName    -- The attribute name
 AttributeType    -- The attribute type
 Cardinality      -- Cardinality of the policy attribute
 DefaultValue     -- Default value for the attribute
 Description      -- Description of the attribute
</pre> <h2>STRING OVERLOADING</h2>
<p>In string context, the object will return the Attribute Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB::PolicyType</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
