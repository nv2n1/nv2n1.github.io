---
title: "VM::EC2::Instance::IamProfile(3)"
name: "vm-ec2-instance-iamprofile"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-iamprofile/"
description: "VM::EC2::Instance::IamProfile – Object describing an Amazon EC2 Identity Access Management profile"
---

<p>VM::EC2::Instance::IamProfile – Object describing an Amazon EC2 Identity Access Management profile</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  my $instance = $ec2-&gt;describe_instances('i-123456');
  my $profile  = $instance-&gt;iamInstanceProfile;
  print $profile-&gt;arn,"\n";
  print $profile-&gt;id,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon IAM profile associated with an instance.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> arn    The Amazon resource name (ARN) of the IAM Instance Profile (IIP)
        associated with the instance.
 id     The ID of the IIP associated with the instance.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the arn.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
