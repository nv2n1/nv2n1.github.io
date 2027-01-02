---
title: "VM::EC2::DB::IPRange(3)"
name: "vm-ec2-db-iprange"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-iprange/"
description: "VM::EC2::DB::IPRange – An RDS Database IP Range"
---

<p>VM::EC2::DB::IPRange – An RDS Database IP Range</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 $group = $ec2-&gt;revoke_db_security_group_ingress(-db_security_group_name =&gt; 'dbgroup',
                                                    -cidrip =&gt; '10.10.10.10/32');
 print $_,"\n" foreach grep { $_-&gt;Status eq 'authorized' } $group-&gt;IPRanges;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an IP Range in a DB Security group.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object returns the CIDRIP.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
