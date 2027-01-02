---
title: "VM::EC2::DB::AvailabilityZone(3)"
name: "vm-ec2-db-availabilityzone"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-availabilityzone/"
description: "VM::EC2::DB::AvailabilityZone – An RDS Database Availability Zone"
---

<p>VM::EC2::DB::AvailabilityZone – An RDS Database Availability Zone</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 @options = $ec2-&gt;describe_orderable_db_instance_options(-engine =&gt; 'mysql');
 foreach $option (grep { $_-&gt;DBInstanceClass eq 'db.m2.4xlarge' } @options) {
   foreach $zone (grep { $_-&gt;ProvisionedIopsCapable } $option-&gt;AvailabilityZones) {
     print $option-&gt;Engine,' ',$option-&gt;EngineVersion,' ',$zone,"\n";
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Availability Zone as part of an Orderable DB Instance Option. Return as an element of a VM::EC2-&gt;<b>describe_orderable_db_instance_options()</b> call.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Availability Zone name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
