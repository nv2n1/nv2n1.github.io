---
title: "VM::EC2::Instance::Set(3)"
name: "vm-ec2-instance-set"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-set/"
description: "VM::EC2::Instance::Set – Object describing a set of instances"
---

<p>VM::EC2::Instance::Set – Object describing a set of instances</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @instances = $ec2-&gt;run_instances(-image_id=&gt;'ami-12345');
  for my $i (@instances) {
     $res    = $i-&gt;reservationId;
     $req    = $i-&gt;requesterId;
     $owner  = $i-&gt;ownerId;
     @groups = $i-&gt;groups;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used internally to manage the output of VM::EC2-&gt;<b>run_instances()</b>, which returns information about the reservation and security groups as well as the list of launched instances. Because reservations are infrequently used, this object is not used directly; instead the reservation and requester IDs contained within it are stored in the VM::EC2::Instance objects returned by <b>run_instances()</b>.</p> <h2>METHODS</h2>
<p>One object method is supported:</p> <h3>@instances = $reservation_set-&gt;<b>instances()</b></h3>
<p>This will return the instances contained within the instance set.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
