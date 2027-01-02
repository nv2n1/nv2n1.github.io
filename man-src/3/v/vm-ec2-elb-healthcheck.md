---
title: "VM::EC2::ELB::HealthCheck(3)"
name: "vm-ec2-elb-healthcheck"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-healthcheck/"
description: "VM::EC2::ELB:HealthCheck – Load Balancer Health Check Parameters"
---

<p>VM::EC2::ELB:HealthCheck – Load Balancer Health Check Parameters</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $lb = $ec2-&gt;describe_load_balancers('my-lb');
  my $hc                   = $lb-&gt;HealthCheck;
  my $interval             = $hc-&gt;Interval;
  my $target               = $hc-&gt;Target;
  my $healthy_threshold    = $hc-&gt;HealthyThreshold;
  my $unhealthy_threshold  = $hc-&gt;UnhealthyThreshold;
  my $timeout              = $hc-&gt;Timeout;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the parameters used to perform healthchecks on a load balancer. Generally you will not call this directly, as all its methods are passed through by the VM::EC2::ELB object returned from the <b>HealthCheck()</b> call.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> Interval           -- The time interval between health checks
 Target             -- The target protocol protocol and port of the check
 HealthyThreshold   -- The number of successive positive health checks that 
                       need to be completed to be marked as healthy
 UnhealthyThreshold -- The number of successive negative health checks that
                       need to be completed to be marked as unhealthy
 Timeout            -- The time interval of what is considered a timeout
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate object parameters as a series of Key:Value strings</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Snapshot VM::EC2::ELB</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
