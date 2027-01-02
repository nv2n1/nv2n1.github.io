---
title: "VM::EC2::DB::SecurityGroup::Membership(3)"
name: "vm-ec2-db-securitygroup-membership"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-securitygroup-membership/"
description: "VM::EC2::DB::SecurityGroup::Membership – An RDS Database Security Group Membership"
---

<p>VM::EC2::DB::SecurityGroup::Membership – An RDS Database Security Group Membership</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 my $db = $ec2-&gt;describe_db_instance(...);
 my @grps = $db-&gt;DBSecurityGroups;</code></pre><h2>METHODS</h2>
<pre> DBSecurityGroupName        -- The security group name
 Status                     -- The security group status
 name                       -- Alias for DBSecurityGroupName
 status                     -- Alias for Status
 db_security_group          -- returns an VM::EC2::DB::SecurityGroup object
</pre> <h2>DESCRIPTION</h2>
<p>This object describes a DB Security Group Membership. It is a response element in calls that return a DB instance object.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Security Group Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
