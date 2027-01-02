---
title: "VM::EC2::ELB::TagDescription(3)"
name: "vm-ec2-elb-tagdescription"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb-tagdescription/"
description: "VM::EC2::ELB:TagDescription – Load Balancer Tag Description"
---

<p>VM::EC2::ELB:TagDescription – Load Balancer Tag Description</p> <h2>DESCRIPTION</h2>
<p>This object is used to contain the TagDescription data type. It one of the response elements of the DescribeTags API call. This data type is not returned by any function.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> LoadBalancerName  -- Returns the load balancer name.
 Tags              -- Returns a hash of tags associated with the load balancer
</pre> <h2>STRING OVERLOADING</h2>
<p>NONE.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB</p> <h2>AUTHOR</h2>
<p>Lance Kinley E&gt;lb&gt;lkinley@loyaltymethods.comE&gt;gt&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
