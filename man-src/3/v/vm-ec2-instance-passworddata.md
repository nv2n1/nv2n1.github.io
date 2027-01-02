---
title: "VM::EC2::Instance::PasswordData(3)"
name: "vm-ec2-instance-passworddata"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-passworddata/"
description: "VM::EC2::PasswordData – Object describing the administrative password stored in an EC2 Windows instance"
---

<p>VM::EC2::PasswordData – Object describing the administrative password stored in an EC2 Windows instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instances(-instance_id=&gt;'i-12345');
  $pass     = $instance-&gt;password_data;
  print $pass-&gt;password,"\n";
  print $pass-&gt;timestamp,"\n"</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the administrative password stored in a Windows EC2 instance. It is returned by calling either VM::EC2-&gt;get_password_data or a VM::EC2::Instance object's <b>password_data()</b> method.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> instanceId    -- ID of the instance
 timestamp     -- The time the data was last updated.
 passwordData  -- The password of the instance.
 password()    -- Same as passwordData().
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the password.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
