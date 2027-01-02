---
title: "VM::EC2::ELB::Attributes::ConnectionSettings(3)"
name: "vm-ec2-elb-attributes-connectionsettings"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-attributes-connectionsettings/"
description: "VM::EC2::ELB:Attributes::ConnectionSettings – Object describing the ConnectionSettings attribute of an Elastic Load Balancer."
---

<p>VM::EC2::ELB:Attributes::ConnectionSettings – Object describing the ConnectionSettings attribute of an Elastic Load Balancer.</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2           = VM::EC2-&gt;new(...);
 my $lb            = $ec2-&gt;describe_load_balancer_attributes('my-lb');
 my $conn_settings = $lb-&gt;ConnectionSettings;</code></pre><h2>DESCRIPTION</h2>
<p>This object is returned as part of the DescribeLoadBalancerAttributes API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> IdleTimeout           --  Specifies the time (in seconds) the connection is
                           allowed to be idle (no data has been sent over the
                           connection) before it is closed by the load balancer.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the instance state.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
