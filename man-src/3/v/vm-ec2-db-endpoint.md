---
title: "VM::EC2::DB::Endpoint(3)"
name: "vm-ec2-db-endpoint"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-endpoint/"
description: "VM::EC2::DB::Endpoint – An RDS Database Endpoint"
---

<p>VM::EC2::DB::Endpoint – An RDS Database Endpoint</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 ($i) = $ec2-&gt;describe_db_instances(-db_instance_identifier =&gt; 'mydb');
 print $i-&gt;Endpoint,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the endpoint of a DB Instance.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object returns a string containing the Address and Port of the endpoint in the form 'Address:Port'.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
