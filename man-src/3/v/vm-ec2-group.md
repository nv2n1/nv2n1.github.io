---
title: "VM::EC2::Group(3)"
name: "vm-ec2-group"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-group/"
description: "VM::EC2::Group – Object describing an Amazon EC2 security group name"
---

<p>VM::EC2::Group – Object describing an Amazon EC2 security group name</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instances(-instance_id=&gt;'i-12345');
  my @groups = $instance-&gt;groups;
  for my $g (@groups) {
    my $id      = $g-&gt;groupId;
    my $name    = $g-&gt;groupName;
    # get the security group details
    my $sg      = $ec2-&gt;describe_security_group($g);
    my $permissions = $sg-&gt;ipPermissions;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the name and ID of a security group. It is returned by an instance's <b>groups()</b> method. This object does not provide any of the details about the security group, but you can use it in a call to VM::EC2-&gt;<b>describe_security_group()</b> to get details about the security group's allowed ports, etc.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> groupId   -- the group ID
 groupName -- the group's name
</pre>
<p>For convenience, the object also provides a <b>permissions()</b> method that will return the fully detailed VM::EC2::SecurityGroup:</p>

<pre> $details = $group-&gt;permissions()
</pre>
<p>See VM::EC2::SecurityGroup</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the groupId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Object VM::EC2::Generic VM::EC2::SecurityGroup</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
