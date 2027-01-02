---
title: "VM::EC2::DB::Event::Category(3)"
name: "vm-ec2-db-event-category"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-event-category/"
description: "VM::EC2::DB::Event::Category – An RDS Database Event Category"
---

<p>VM::EC2::DB::Event::Category – An RDS Database Event Category</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  $db_cat = $ec2-&gt;describe_event_categories(-source_type =&gt; 'db-instance');
  print $_,"\n" foreach $db_cat-&gt;EventCategories;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an RDS Event Category. It is the resultant output of the VM::EC2-&gt;<b>describe_event_categories()</b> function.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will output the source type followed by a comma delimited list of event categories.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
