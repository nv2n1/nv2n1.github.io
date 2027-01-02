---
title: "VM::EC2::VPC::InternetGateway(3)"
name: "vm-ec2-vpc-internetgateway"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-internetgateway/"
description: "VM::EC2::VPC::InternetGateway – A VPC internet gateway"
---

<p>VM::EC2::VPC::InternetGateway -- A VPC internet gateway</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2      = VM::EC2-&gt;new(...);
 my @gateways = $ec2-&gt;describe_internet_gateways;
 
 for my $gw (@gateways) {
    print $gw-&gt;internetGatewayId,"\n";
    my @attachments = $gw-&gt;attachments;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object provides information about EC2 Virtual Private Cloud internet gateways, which, together with routing tables, allow instances within a VPC to communicate with the outside world.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> internetGatewayId   -- the ID of the gateway
 attachments         -- An array of VM::EC2::VPC::InternetGateway::Attachment
                        objects, each describing a VPC attached to this gateway.
</pre>
<p>This class supports the VM::EC2 tagging interface. See VM::EC2::Generic for information.</p>
<p>In addition, this object supports the following convenience methods:</p>

<pre> attach($vpc)          -- Attach this gateway to the indicated VPC (ID or
                          VM::EC2::VPC object).
 detach($vpc)          -- Detach this gateway from the indicated VPC (ID or
                          VM::EC2::VPC object).
 refresh               -- Refreshes the contents of the object, primarily to
                          check for changes in attachment state.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the internet gateway ID.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::VPC</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
