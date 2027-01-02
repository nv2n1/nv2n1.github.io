---
title: "VM::EC2::ELB::Attributes(3)"
name: "vm-ec2-elb-attributes"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-attributes/"
description: "VM::EC2::ELB:Attributes – Object describing the attributes of an Elastic Load Balancer."
---

<p>VM::EC2::ELB:Attributes – Object describing the attributes of an Elastic Load Balancer.</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2           = VM::EC2-&gt;new(...);
 my $lb            = $ec2-&gt;describe_load_balancer_attributes('my-lb');
 my $access_log    = $lb-&gt;AccessLog;
 my $conn_drain    = $lb-&gt;ConnectionDraining;
 my $conn_settings = $lb-&gt;ConnectionSettings;
 my $cross_zone    = $lb-&gt;CrossZoneLoadBalancing;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the parameters returned by a DescribeLoadBalancerAttributes API call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> AccessLog                --  If enabled, the load balancer captures detailed
                              information of all the requests and delivers the
                              information to the Amazon S3 bucket that you
                              specify.
 ConnectionDraining       --  If enabled, the load balancer allows existing
                              requests to complete before the load balancer
                              shifts traffic away from a deregistered or
                              unhealthy back-end instance.
 ConnectionSettings       --  By default, the Elastic Load Balancer maintains a
                              60-second idle connection timeout for both front-
                              end and back-end connections of your load
                              balancer. If the ConnectionSettings attribute is
                              set, Elastic Load Balancing will allow the
                              connections to remain idle (no data is sent over
                              the connection) for the specified duration.
 CrossZoneLoadBalancing   --  If enabled, the load balancer routes the request
                              traffic evenly across all back-end instances
                              regardless of the Availability Zones.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the instance state.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
