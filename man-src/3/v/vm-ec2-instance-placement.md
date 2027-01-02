---
title: "VM::EC2::Instance::Placement(3)"
name: "vm-ec2-instance-placement"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-placement/"
description: "VM::EC2::Instance::Placement – Object describing an Amazon EC2 instance's placement"
---

<p>VM::EC2::Instance::Placement – Object describing an Amazon EC2 instance's placement</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the placement of an instance in an Amazon EC2 availability region and cluster group. It is returned by VM::EC2-&gt;describe_instances</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre>  availabilityZone   -- The availability zone of the instance.
  groupName          -- The name of the placement group in a
                        cluster computing instance.
  tenancy            -- Tenancy of the instance, e.g. &quot;dedicated&quot;.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the availabilityZone.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
