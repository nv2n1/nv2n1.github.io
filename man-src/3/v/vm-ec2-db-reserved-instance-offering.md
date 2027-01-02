---
title: "VM::EC2::DB::Reserved::Instance::Offering(3)"
name: "vm-ec2-db-reserved-instance-offering"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-reserved-instance-offering/"
description: "VM::EC2::DB::Reserved::Instance::Offering – An RDS Database Reserved Instance Offering"
---

<p>VM::EC2::DB::Reserved::Instance::Offering – An RDS Database Reserved Instance Offering</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 my @i = $ec2-&gt;describe_reserved_db_instances_offerings;
 print "$_\n" foreach grep { $_-&gt;MultiAZ } @i;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an RDS Reserved Instance Offering. It is returned by the VM::EC2-&gt;<b>describe_reserved_db_instances_offerings()</b> call.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object returns a formatted string containing all the data available on the reserved instance offering.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
