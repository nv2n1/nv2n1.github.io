---
title: "VM::EC2::DB::PendingModifiedValues(3)"
name: "vm-ec2-db-pendingmodifiedvalues"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-pendingmodifiedvalues/"
description: "VM::EC2::DB::PendingModifiedValues – An RDS Database Pending Modified Values object"
---

<p>VM::EC2::DB::PendingModifiedValues – An RDS Database Pending Modified Values object</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 $db = $ec2-&gt;modify_db_instance(...);
 $pending = $db-&gt;PendingModifiedValues;
 foreach $p ($pending-&gt;valid_fields) {
    print $p,' ',$pending-&gt;$p,"\n" if $pending-&gt;$p;
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the changes to a DB instance that are currently pending.</p> <h2>STRING OVERLOADING</h2>
<p>none</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
