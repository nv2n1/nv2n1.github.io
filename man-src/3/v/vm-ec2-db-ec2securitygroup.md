---
title: "VM::EC2::DB::EC2SecurityGroup(3)"
name: "vm-ec2-db-ec2securitygroup"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-ec2securitygroup/"
description: "VM::EC2::DB::EC2SecurityGroup – An RDS Database EC2 Security Group"
---

<p>VM::EC2::DB::EC2SecurityGroup – An RDS Database EC2 Security Group</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 $group = $ec2-&gt;authorize_db_security_group_ingress(-db_security_group_name =&gt; 'dbgroup',
                                                    -ec2_security_group_name =&gt; 'ec2group',
                                                    -ec2_security_group_owner_id =&gt; '123456789123');
 print $_,"\n" foreach $group-&gt;EC2SecurityGroups;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an EC2 Security Group that is authorized in a DB Security Group.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object returns the EC2 Security Group ID.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
