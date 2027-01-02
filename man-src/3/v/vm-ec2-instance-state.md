---
title: "VM::EC2::Instance::State(3)"
name: "vm-ec2-instance-state"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-state/"
description: "VM::EC2::State – Object describing the state of an EC2 instance"
---

<p>VM::EC2::State – Object describing the state of an EC2 instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instances(-instance_id=&gt;'i-12345');
  $state    = $instance-&gt;state;
  $code     = $state-&gt;code;
  $name     = $state-&gt;name;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the state of an Amazon EC2 instance. It is returned by calling the <b>state()</b> method of an VM::EC2::Instance, and is also returned by VM::EC2-&gt;<b>start_instances()</b>, <b>stop_instances()</b> and <b>terminate_instances()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> code           -- The state code
 name           -- The state name
   Code                            Name
   ----                            -------
    0                              pending
   16                              running
   32                              shutting-down
   48                              terminated
   64                              stopping
   80                              stopped
  272                              &lt;none&gt;
</pre>
<p>Code 272 is said to correspond to a problem with the instance host.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::State VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
