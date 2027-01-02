---
title: "VM::EC2::DB::Option::Group::Option(3)"
name: "vm-ec2-db-option-group-option"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-option-group-option/"
description: "VM::EC2::DB::Option::Group::Option – An RDS Database Option Group Option"
---

<p>VM::EC2::DB::Option::Group::Option – An RDS Database Option Group Option</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 @options = $ec2-&gt;describe_option_group_options(-engine_name =&gt; 'oracle-se1');
 foreach $option (@options) {
   print $option-&gt;Name,' ',$option-&gt;MajorEngineVersion,"\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Option Group Option, as returned by the VM::EC2-&gt;<b>describe_option_group_options()</b> call.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, the object returns the Option Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
