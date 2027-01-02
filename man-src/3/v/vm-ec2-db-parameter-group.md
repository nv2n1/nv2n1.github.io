---
title: "VM::EC2::DB::Parameter::Group(3)"
name: "vm-ec2-db-parameter-group"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-parameter-group/"
description: "VM::EC2::DB::Parameter::Group – An RDS Database Parameter Group"
---

<p>VM::EC2::DB::Parameter::Group – An RDS Database Parameter Group</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 my @grps = $ec2-&gt;describe_db_parameter_groups();
 print $_,"\n" foreach @grps;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a DB Parameter Group. It is the result of a VM::EC2-&gt;create_db_parameter_group and VM::EC2-&gt;describe_db_parameter_groups call and is an element returned by other calls.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Parameter Group Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
