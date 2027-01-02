---
title: "VM::EC2::DB::SecurityGroup(3)"
name: "vm-ec2-db-securitygroup"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-securitygroup/"
description: "VM::EC2::DB::SecurityGroup – An RDS Database Security Group"
---

<p>VM::EC2::DB::SecurityGroup – An RDS Database Security Group</p> <h2>SYNOPSIS</h2>
<pre><code> $ec2     = VM::EC2-&gt;new(...);
 @sg = $ec2-&gt;describe_db_security_groups;
 foreach $group (@sg) {
   print $_,"\n" foreach $group-&gt;IPRanges;
   print $_-&gt;group_name,"\n" foreach $group-&gt;EC2SecurityGroups;
 }</code></pre><h2>METHODS</h2>
<pre> DBSecurityGroupDescription    -- The description of the DB security group
 DBSecurityGroupName           -- The name of the DB security group
 EC2SecurityGroups             -- EC2 security groups enabled in the DB group
 IPRanges                      -- IP Ranges enabled in the DB group
 OwnerId                       -- The Owner ID of the DB security group
 VpcId                         -- The VPC ID of the DB security group
 ec2_security_groups           -- Alias for EC2SecurityGroups
 ip_ranges                     -- Alias for IPRanges
</pre> <h2>DESCRIPTION</h2>
<p>This object represents a DB Security Group. It is the resultant output of the VM::EC2-&gt;<b>describe_db_security_groups()</b>, VM::EC2-&gt;<b>authorize_db_security_group_ingress()</b>, VM::EC2-&gt;<b>create_db_security_group()</b>, and VM::EC2-&gt;<b>revoke_db_security_group_ingress()</b> calls.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object outputs the DB Security Group Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
