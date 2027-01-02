---
title: "VM::EC2::ELB::Policies::LBCookieStickinessPolicy(3)"
name: "vm-ec2-elb-policies-lbcookiestickinesspolicy"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-policies-lbcookiestickinesspolicy/"
description: "VM::EC2::ELB::Policies::LBCookieStickinessPolicy – Object describing a Load Balancer Cookie Stickiness Policy"
---

<p>VM::EC2::ELB::Policies::LBCookieStickinessPolicy – Object describing a Load Balancer Cookie Stickiness Policy</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2          = VM::EC2-&gt;new(...);
  $lb           = $ec2-&gt;describe_load_balancers('my-lb');
  $p            = $lb-&gt;Policies;
  @lb_policies  = $p-&gt;LBCookieStickinessPolicies;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the parameters used to create an</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> PolicyName              -- The name of the policy
 CookieExpirationPeriod  -- Expiration period for the policy
</pre> <h2>STRING OVERLOADING</h2>
<p>In string context, the object will return the policy name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB VM::EC2::ELB::Policies</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
