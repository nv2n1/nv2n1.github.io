---
title: "VM::EC2::VPC::NetworkAcl::Association(3)"
name: "vm-ec2-vpc-networkacl-association"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-networkacl-association/"
description: "VM::EC2::VPC::NetworkAcl::Association – The association between a network acl and a subnet"
---

<p>VM::EC2::VPC::NetworkAcl::Association – The association between a network acl and a subnet</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2      = VM::EC2-&gt;new(...);
 my $acl      = $ec2-&gt;describe_network_acls(-network_acl_id=&gt;'acl-12345678');
 my @assoc    = $acl-&gt;associations;
 foreach my $a (@assoc) {
     print $a-&gt;networkAclAssociationId,"\n",
           $a-&gt;networkAclId,"\n",
           $a-&gt;subnetId,"\n";
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC network ACL association</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> networkAclAssociationId -- An identifier representing the 
                            association between a network ACL 
                            and a subnet.
 networkAclId            -- The ID of the network ACL in the
                            association.
 subnetId                -- The ID of the subnet in the association.
</pre>
<p>The following convenience methods are supported:</p>

<pre> network_acl             -- A VM::EC2::VPC::NetworkAcl object
 subnet                  -- A VM::EC2::VPC::Subnet object
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the subnetId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC VM::EC2::VPC::NetworkAcl VM::EC2::VPC::Subnet</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
