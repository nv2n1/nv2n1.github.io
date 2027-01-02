---
title: "VM::EC2::Spot::Status(3)"
name: "vm-ec2-spot-status"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-spot-status/"
description: "VM::EC2::Spot::Status – Object describing an Amazon EC2 spot instance status message"
---

<p>VM::EC2::Spot::Status – Object describing an Amazon EC2 spot instance status message</p> <h2>SYNOPSIS</h2>
<pre><code>See "SPOT INSTANCES" in VM::EC2, and VM::EC2::Spot::InstanceRequest.</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 spot instance status message, which is returned by a VM::EC2::Spot::InstanceRequest object's <b>status()</b> method. It provides information about the spot instance request status.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> code              -- the status code of the request.
 updateTime        -- the time the status was stated.
 message           -- the description for the status code for the Spot request.
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Spot::InstanceRequest VM::EC2::Error</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
