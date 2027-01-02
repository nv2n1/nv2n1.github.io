---
title: "VM::EC2::DB::Parameter(3)"
name: "vm-ec2-db-parameter"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-parameter/"
description: "VM::EC2::DB::Parameter – An RDS Database Parameter"
---

<p>VM::EC2::DB::Parameter – An RDS Database Parameter</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 @params = $ec2-&gt;describe_db_parameters(-db_parameter_group_name =&gt; 'mygroup');
 print $_,"\n" foreach @params;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a DB Parameter, used as a response element in the VM::EC2-&gt;<b>describe_engine_default_parameters()</b> and VM::EC2-&gt;<b>describe_db_parameters()</b> calls.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object returns a string of Name=Value</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
