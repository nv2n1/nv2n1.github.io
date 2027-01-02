---
title: "VM::EC2::ELB::Listener(3)"
name: "vm-ec2-elb-listener"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-listener/"
description: "VM::EC2::ELB:Listener – Elastic Load Balancer Listener"
---

<p>VM::EC2::ELB:Listener – Elastic Load Balancer Listener</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2             = VM::EC2-&gt;new(...);
 my $lb              = $ec2-&gt;describe_load_balancers('my-lb');
 my @http_listeners  = map { grep { $_-&gt;LoadBalancerPort eq '80' } $_-&gt;Listener } $lb-&gt;ListenerDescriptions;</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe a listener attached to an Elastic Load Balancer.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> Protocol           -- The protocol of the load balancer listener
 LoadBalancerPort   -- The port the listener is listening on
 InstanceProtocol   -- The protocol the load balancer uses to communicate
                       with the instance
 InstancePort       -- The port on the instance the load balancer connects to
 SSLCertificateId   -- The ARN string of the server certificate
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will return a string containing all the parameters of the listener in a pretty format.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB VM::EC2::ELB::ListenerDescription</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
