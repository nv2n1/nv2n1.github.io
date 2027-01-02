---
title: "VM::EC2::ELB::ListenerDescription(3)"
name: "vm-ec2-elb-listenerdescription"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-listenerdescription/"
description: "VM::EC2::ELB:ListenerDescription – Load Balancer Listener Description"
---

<p>VM::EC2::ELB:ListenerDescription – Load Balancer Listener Description</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2    = VM::EC2-&gt;new(...);
 my $lb     = $ec2-&gt;describe_load_balancers('my-lb');
 my @lds    = $lb-&gt;ListenerDescriptions;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the ListenerDescription data type, which is part of the response elements of a DescribeLoadBalancers API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> PolicyNames -- Returns the policy names associated with the listener
 Listener    -- returns a L&lt;VM::EC2::ELB::Listener&gt; object
</pre> <h2>STRING OVERLOADING</h2>
<p>NONE.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Listener</p> <h2>AUTHOR</h2>
<p>Lance Kinley E&gt;lb&gt;lkinley@loyaltymethods.comE&gt;gt&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
