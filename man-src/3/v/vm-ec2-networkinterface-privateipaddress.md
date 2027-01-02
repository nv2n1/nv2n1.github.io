---
title: "VM::EC2::NetworkInterface::PrivateIpAddress(3)"
name: "vm-ec2-networkinterface-privateipaddress"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-networkinterface-privateipaddress/"
description: "VM::EC2::NetworkInterface::PrivateIpAddress – Manage EC2 private IP address"
---

<p>VM::EC2::NetworkInterface::PrivateIpAddress – Manage EC2 private IP address</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
 ...</code></pre><h2>DESCRIPTION</h2>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> privateIpAddress
 privateDnsName
 primary
 association
</pre>
<p>In addition, this object supports the following convenience methods:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the VPC ID.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
