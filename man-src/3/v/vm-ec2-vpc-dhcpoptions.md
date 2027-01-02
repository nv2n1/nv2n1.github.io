---
title: "VM::EC2::VPC::DhcpOptions(3)"
name: "vm-ec2-vpc-dhcpoptions"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-dhcpoptions/"
description: "VM::EC2::VPC::DhcpOptions – DHCP options set for an AWS Virtual Private Cloud"
---

<p>VM::EC2::VPC::DhcpOptions -- DHCP options set for an AWS Virtual Private Cloud</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2     = VM::EC2-&gt;new(...);
 my $vpc     = $ec2-&gt;create_vpc('10.0.0.0/16');
 my $options = $ec2-&gt;create_dhcp_options(-domain_name=&gt;'test.com',
                                         -domain_name_servers=&gt;['204.16.255.55','216.239.34.10']);
 $vpc-&gt;set_dhcp_options($options);</code></pre><h2>DESCRIPTION</h2>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> dhcpOptionsId         -- ID of the dhcp options
 dhcpConfigurationSet  -- Hash of options
</pre>
<p>In addition, this object supports the following convenience methods:</p>

<pre> options()                -- return list of DHCP options contained in this set
 option('option-name')    -- return list of values for the named option. Note
                               that all options correspond to a list; calling in
                               a scalar context will return size of the list
 associate_vpc($vpc_id)   -- Associate these options with the given VPC.
 associated_vpcs()        -- Return list of VPCs associated with the DHCP option set.
 as_string()              -- returns a string concatenation of all options
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the dhcp ID.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
