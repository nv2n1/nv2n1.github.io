---
title: "VM::EC2::AccountAttributes(3)"
name: "vm-ec2-accountattributes"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-accountattributes/"
description: "VM::EC2::AccountAttributes – Object describing an Amazon EC2 account attributes set"
---

<p>VM::EC2::AccountAttributes – Object describing an Amazon EC2 account attributes set</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $attr     = $ec2-&gt;describe_account_attributes('default-vpc');
  print $attr-&gt;name,' : ',join(',',$attr-&gt;values),"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents values of a account attribute</p> <h2>METHODS</h2>
<p>These object methods are supported: <br/> AttributeName -- The attribute name <br/> AttributeValueSet -- The attribute value set <br/> name -- alias for AttributeName <br/> values -- returns array of values returned in AttributeValueSet</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will return a string containing the name and values for the format name=value1,value2,etc</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Object VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
