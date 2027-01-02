---
title: "VM::EC2::NetworkInterface::Association(3)"
name: "vm-ec2-networkinterface-association"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-networkinterface-association/"
description: "VM::EC2::NetworkInterface::Association – Object representing an association of a network interface with an elastic public IP address"
---

<p>VM::EC2::NetworkInterface::Association -- Object representing an association of a network interface with an elastic public IP address</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  my $ec2 = VM::EC2-&gt;new(...);
  my $interface   = $ec2-&gt;describe_network_interfaces('eni-12345');
  my $association = $interface-&gt;association;
  my $id          = $association-&gt;associationId;
  my $public_ip   = $association-&gt;ipOwnerId;
  my $address     = $association-&gt;address;</code></pre><h2>DESCRIPTION</h2>
<p>This object provides access to an elastic address association object, which reversibly associates an elastic public IP address with an elastic network interface (ENI).</p>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> associationId
 publicIp
 publicDnsName
 ipOwnerId
 allocationId
</pre>
<p>In addition, this object supports the following convenience method:</p>

<pre> address() -- Returns the VM::EC2::Address object involved in the
              association.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the public IP address.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
