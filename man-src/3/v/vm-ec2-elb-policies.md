---
title: "VM::EC2::ELB::Policies(3)"
name: "vm-ec2-elb-policies"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-policies/"
description: "VM::EC2::ELB:Policies – Elastic Load Balancer Policies"
---

<p>VM::EC2::ELB:Policies – Elastic Load Balancer Policies</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2            = VM::EC2-&gt;new(...);
 my $lb             = $ec2-&gt;describe_load_balancers('my-lb');
 my $p              = $lb-&gt;Policies;
 my @lb_policies    = $p-&gt;LBCookieStickinessPolicies;
 my @app_policies   = $p-&gt;AppCookieStickinessPolicies;
 my @other_policies = $p-&gt;OtherPolicies;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the policies that are attached to an Elastic Load Balancer, segregated by type. To more easily obtain a full list of policies associated with the ELB, used the VM::EC2-&gt;<b>describe_load_balancers()</b> method.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> AppCookieStickinessPolicies  -- Application-based cookie stickiness policies
 LBCookieStickinessPolicies   -- Load Balancer-based cookie stickiness policies
 OtherPolicies                -- Other Policies
</pre> <h2>STRING OVERLOADING</h2>
<p>NONE.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
