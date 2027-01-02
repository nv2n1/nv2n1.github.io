---
title: "VM::EC2::ReservedInstance::Modification(3)"
name: "vm-ec2-reservedinstance-modification"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance-modification/"
description: "VM::EC2::ReservedInstance::Modification – Object describing an Amazon EC2 reserved instance listing modification"
---

<p>VM::EC2::ReservedInstance::Modification – Object describing an Amazon EC2 reserved instance listing modification</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @mods = $ec2-&gt;describe_reserved_instances_modifications();
  for my $m (@mods) {
    print $m-&gt;reservedInstancesModificationId,"\n";
    print $m-&gt;createDate,"\n";
    print $m-&gt;status,"\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance modification, as returned by VM::EC2-&gt;<b>describe_reserved_instances_modifications()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> reservedInstancesModificationId  -- ID of this modification
 clientToken                      -- The idempotency token you provided when you
                                     created the listing
 reservedInstancesId              -- The ID of the Reserved Instance
 
 modificationResult               -- Contains target configurations along with
                                     their corresponding new Reserved Instance
                                     IDs
 createDate                       -- The time when the modification request was
                                     created
 updateDate                       -- Time when the modification request was last
                                     updated
 effectiveDate                    -- Time for the modification to become
                                     effective
 status                           -- The status of the Reserved Instances
                                     modification request
                                     Valid values:
                                      processing | fulfilled | failed
 statusMessage                    -- The reason for the current status
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the reservedInstancesModificationId</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
