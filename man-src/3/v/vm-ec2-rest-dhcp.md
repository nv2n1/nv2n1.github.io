---
title: "VM::EC2::REST::dhcp(3)"
name: "vm-ec2-rest-dhcp"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-dhcp/"
description: "VM::EC2::REST::dhcp"
---

<pre><code> use VM::EC2 qw(:vpn);</code></pre><h2>METHODS</h2>
<p>These methods manage DHCP Option objects, which can then be applied to a VPC to configure the DHCP options applied to running instances. You get these methods when you import the tag &quot;:vpn&quot;.</p>
<p>Implemented: <br/> AssociateDhcpOptions <br/> CreateDhcpOptions <br/> DeleteDhcpOptions <br/> DescribeDhcpOptions</p>
<p>Unimplemented; <br/> (none)</p> <h3>$options = $ec2-&gt;create_dhcp_options(\%configuration_list)</h3>
<p>This method creates a DhcpOption object, The single required argument is a configuration list hash (which can be passed either as a hashref or a flattened hash) with one or more of the following keys:</p>

<pre> -domain_name            Domain name for instances running in this VPC.
 -domain_name_servers    Scalar or arrayref containing up to 4 IP addresses of
                         domain name servers for this VPC.
 -ntp_servers            Scalar or arrayref containing up to 4 IP addresses
                         of network time protocol servers
 -netbios_name_servers   Scalar or arrayref containing up to 4 IP addresses for
                         NetBIOS name servers.
 -netbios_node_type      The NetBios node type (1,2,4 or 8). Amazon recommends
                         using &quot;2&quot; at this time.
</pre>
<p>On successful completion, a VM::EC2::VPC::DhcpOptions object will be returned. This can be associated with a VPC using the VPC object's <b>set_dhcp_options()</b> method:</p>

<pre> $vpc     = $ec2-&gt;create_vpc(...);
 $options = $ec2-&gt;create_dhcp_options(-domain_name=&gt;'test.com',
                                      -domain_name_servers=&gt;['204.16.255.55','216.239.34.10']);
 $vpc-&gt;set_dhcp_options($options);
</pre> <h3>$success = $ec2-&gt;delete_dhcp_options($dhcp_id)</h3>
<p>Delete the indicated DHCPOptions, returning true if successful. You may also use the named argument -dhcp_options_id..</p> <h3>@options = $ec2-&gt;describe_dhcp_options(@option_ids)</h3> <h3>@options = $ec2-&gt;describe_dhcp_options(\%filters)</h3> <h3>@options = $ec2-&gt;describe_dhcp_options(-dhcp_options_id=&gt;$id, -filter =&gt; \%filters)</h3>
<p>This method returns a list of VM::EC2::VPC::DhcpOptions objects, which describe a set of DHCP options that can be assigned to a VPC. Called with no arguments, it returns all DhcpOptions. Pass a list of option IDs or a filter hashref in order to restrict the search.</p>
<p>Optional arguments:</p>

<pre> -dhcp_options_id     Scalar or arrayref of DhcpOption IDs.
 -filter              Hashref of filters.
</pre>
<p>Available filters are described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeDhcpOptions.html.</p> <h3>$success = $ec2-&gt;associate_dhcp_options($vpc_id =&gt; $dhcp_id)</h3> <h3>$success = $ec2-&gt;associate_dhcp_options(-vpc_id =&gt; $vpc_id,-dhcp_options_id =&gt; $dhcp_id)</h3>
<p>Associate a VPC ID with a DHCP option set. Pass an ID of 'default' to restore the default DHCP options for the VPC.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
