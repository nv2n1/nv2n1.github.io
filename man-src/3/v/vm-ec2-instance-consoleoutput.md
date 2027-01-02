---
title: "VM::EC2::Instance::ConsoleOutput(3)"
name: "vm-ec2-instance-consoleoutput"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-consoleoutput/"
description: "VM::EC2::ConsoleOutput – Object describing console output from an Amazon EC2 instance"
---

<p>VM::EC2::ConsoleOutput – Object describing console output from an Amazon EC2 instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instance(-instance_id=&gt;'i-123456'); 
  my $out = $instance-&gt;console_output; 
  print $out,"\n"; 
  my $ts       = $out-&gt;timestamp; 
  my $instance = $out-&gt;instanceId;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the output from the console of a Amazon EC2 instance. The instance may be running, pending or stopped. It is returned by VM::EC2-&gt;<b>get_console_output()</b>, as well as VM::EC2::Instance-&gt;console_output.</p>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> requestId  -- ID of the request that generated this object
 instanceId -- ID of the instance that generated this output 
 timestamp -- Time that this output was generated 
 output    -- Text of the console output
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will act as if its <b>output()</b> method was called, allowing it to be printed or searched directly.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
