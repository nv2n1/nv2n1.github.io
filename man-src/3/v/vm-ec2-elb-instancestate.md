---
title: "VM::EC2::ELB::InstanceState(3)"
name: "vm-ec2-elb-instancestate"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-instancestate/"
description: "VM::EC2::ELB:InstanceState – Object describing the state of an instance attached to a load balancer. It is the result of a DescribeInstanceHealth API call."
---

<p>VM::EC2::ELB:InstanceState – Object describing the state of an instance attached to a load balancer. It is the result of a DescribeInstanceHealth API call.</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2          = VM::EC2-&gt;new(...);
 my $lb           = $ec2-&gt;describe_load_balancers('my-lb');
 my @instance_ids = map { $_-&gt;InstanceId } $lb-&gt;Instances();
 my @states       = $lb-&gt;describe_instance_health(-instances =&gt; \@instance_ids);
 my @down_ids     = map { $_-&gt;InstanceId } grep { $_-&gt;State eq 'OutOfService' } @states;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the parameters returned by a DescribeInstanceHealth API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> InstanceId   -- The Instance ID of the instance attached to the load balancer
 State        -- Specifies the current status of the instance
 ReasonCode   -- Provides information about the cause of OutOfService instances.
                 Specifically, it indicates whether the cause is Elastic Load Balancing 
                 or the instance behind the load balancer
 Description  -- Description of why the instance is in the current state
</pre>
<p>The following convenience methods are supported:</p>

<pre> instance     -- Provides an L&lt;VM::EC2::Instance&gt; object
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the instance state.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
