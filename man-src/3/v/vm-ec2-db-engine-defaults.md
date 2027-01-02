---
title: "VM::EC2::DB::Engine::Defaults(3)"
name: "vm-ec2-db-engine-defaults"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-engine-defaults/"
description: "VM::EC2::DB::Engine::Defaults – An RDS Database Engine Parameter Defaults"
---

<p>VM::EC2::DB::Engine::Defaults – An RDS Database Engine Parameter Defaults</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 my $defaults = $ec2-&gt;describe_engine_default_parameters(-db_parameter_group_family =&gt; 'MySQL5.1')
 my @params = $defaults-&gt;Parameters;
 print $_,"\n" foreach grep { $_-&gt;IsModifiable } @params;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents database engine parameter defaults. It is returned by a VM::EC2-&gt;<b>describe_engine_default_parameters()</b> call.</p> <h2>STRING OVERLOADING</h2>
<p>none</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
