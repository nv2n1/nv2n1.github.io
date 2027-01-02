---
title: "VM::EC2::VPC::InternetGateway::Attachment(3)"
name: "vm-ec2-vpc-internetgateway-attachment"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-internetgateway-attachment/"
description: "VM::EC2::VPC::InternetGateway::Attachment – Attachment of an internet gateway to a VPC"
---

<p>VM::EC2::VPC::InternetGateway::Attachment -- Attachment of an internet gateway to a VPC</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2      = VM::EC2-&gt;new(...);
 my $gw = $ec2-&gt;describe_internet_gateways('igw-12345678');
 my @attachments = $gw-&gt;attachments;
 for my $a (@attachments) {
    print $a-&gt;vpcId,"\n",
          $a-&gt;state,"\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object provides information about the attachment of a EC2 Virtual Private Cloud internet gateway to a VPC.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> vpcId   -- the ID of the VPC
 state   -- the state of the attachment; one of &quot;attaching&quot;, &quot;attached&quot;,
            &quot;detaching&quot; and &quot;detached&quot;
</pre>
<p>In addition, this object supports the following convenience method:</p>

<pre> vpc      -- Return the VM::EC2::VPC object corresponding to the attachment.
                          check for changes in attachment state.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the vpcId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::VPC VM::EC2::VPC::InternetGateway</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
