---
title: "VM::EC2::Security::FederatedUser(3)"
name: "vm-ec2-security-federateduser"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-security-federateduser/"
description: "VM::EC2::Security::FederatedUser – Federated user object"
---

<p>VM::EC2::Security::FederatedUser -- Federated user object</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 use VM::EC2::Security::Policy;
  # on your side of the connection
 $ec2 = VM::EC2-&gt;new(...);  # as usual
 my $policy = VM::EC2::Security::Policy-&gt;new;
 $policy-&gt;allow('DescribeImages','RunInstances');
 my $token = $ec2-&gt;get_federation_token(-name     =&gt; 'TemporaryUser',
                                        -duration =&gt; 60*60*3, # 3 hrs, as seconds
                                        -policy   =&gt; $policy);
 my $user = $token-&gt;federated_user;
 print $user-&gt;arn,"\n";
 print $user-&gt;federated_user_id,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object forms part of the VM::EC2::Security::Token object, which is created when you need to grant temporary access to some or all of your AWS resources to someone who does not have an AWS account.</p> <h2>METHODS</h2>
<pre> arn()   --          Return the Amazon Resource Name unique identifier (ARN)
                        associated with the temporary user, e.g. 
                        arn:aws:sts::123451234512345:federated-user/fred
 federatedUserId() -- Return the user ID for this temporary user, e.g.
                        123451234512345:fred
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate as the ARN.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
