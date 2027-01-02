---
title: "VM::EC2::DB::Engine::Version(3)"
name: "vm-ec2-db-engine-version"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-engine-version/"
description: "VM::EC2::DB::Engine::Version – An RDS Database Engine Version"
---

<p>VM::EC2::DB::Engine::Version – An RDS Database Engine Version</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 @versions = $ec2-&gt;describe_db_engine_versions;
 print $_,"\n" foreach grep { $_-&gt;Engine eq 'mysql' } @versions;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a DB Engine Version, returned from a call to VM::EC2-&gt;<b>describe_db_engine_versions()</b>.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object return the DBEngineVersionDescription.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
