---
title: "VM::EC2::ProductCode(3)"
name: "vm-ec2-productcode"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-productcode/"
description: "VM::EC2::ProductCode – Object describing an Amazon EC2 product code"
---

<p>VM::EC2::ProductCode – Object describing an Amazon EC2 product code</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $volume = $ec2-&gt;describe_volumes('vol-123456');
  for my $g ($volume-&gt;product_codes) {
    my $id      = $g-&gt;productCode;
    my $type    = $g-&gt;type;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the code and type of a product code.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> productCode   -- the product code
 code          -- shorter version of the above
 type          -- the type of product code ('devpay','marketplace')
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the productCode</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Object VM::EC2::Generic VM::EC2::Instance VM::EC2::Volume</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
