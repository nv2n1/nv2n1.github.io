---
title: "VM::EC2::ReservedInstance::Modification::Result(3)"
name: "vm-ec2-reservedinstance-modification-result"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance-modification-result/"
description: "VM::EC2::ReservedInstance::Modification::Result – Object describing an Amazon EC2 reserved instance listing modification result"
---

<p>VM::EC2::ReservedInstance::Modification::Result – Object describing an Amazon EC2 reserved instance listing modification result</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @mods = $ec2-&gt;describe_reserved_instances_modifications();
  for my $m (@mods) {
    print $m-&gt;modificationResult,"\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance modification result, returned by VM::EC2-&gt;<b>describe_reserved_instances_modifications()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> reservedInstancesId              -- The ID of the reserved instance
 targetConfiguration              -- The configuration of the reserved instance
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the reservedInstancesModificationId</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
