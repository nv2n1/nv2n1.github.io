---
title: "VM::EC2::ReservedInstance::Modification::Configuration(3)"
name: "vm-ec2-reservedinstance-modification-configuration"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance-modification-configuration/"
description: "VM::EC2::ReservedInstance::Modification::Configuration – Object describing an Amazon EC2 reserved instance listing modification result configuration"
---

<p>VM::EC2::ReservedInstance::Modification::Configuration – Object describing an Amazon EC2 reserved instance listing modification result configuration</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @mods = $ec2-&gt;describe_reserved_instances_modifications();
  for my $m (@mods) {
    my $result = $m-&gt;modificationResult,"\n";
    my $cfg = $result-&gt;targetConfiguration;
    print $cfg-&gt;availabilityZone;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance modification result configuration returned by VM::EC2-&gt;<b>describe_reserved_instances_modifications()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> availabilityZone   -- The Availability Zone for the modified Reserved Instances
 platform           -- The network platform of the modified Reserved Instances,
                       which is either EC2-Classic or EC2-VPC
 instanceCount      -- The number of modified Reserved Instances
 instanceType       -- The instance type for the modified Reserved Instances
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will return a string containing the availabilityZone,platform,instanceCount,instanceType</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
