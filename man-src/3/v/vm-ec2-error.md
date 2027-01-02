---
title: "VM::EC2::Error(3)"
name: "vm-ec2-error"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-error/"
description: "VM::EC2::Error – Object describing an error emitted by the Amazon API"
---

<p>VM::EC2::Error – Object describing an error emitted by the Amazon API</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instance(-instance_id=&gt;'invalid-name');
  die $ec2-&gt;error if $ec2-&gt;is_error;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an error emitted by the Amazon API. VM::EC2 method calls may return undef under either of two conditions: the request may simply have no results that satisfy it (for example, asking to describe an instance whose ID does not exist), or an error occurred due to invalid parameters or communication problems.</p>
<p>As described in VM::EC2, the VM::EC2-&gt;is_error method returns true if the last method call resulted in an error, and VM::EC2-&gt;error returns the content of the error message.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> message -- the error message
 code    -- the error code
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the code and message into a single string in the format &quot;Message [Code]&quot;.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
