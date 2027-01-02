---
title: "VM::EC2::REST::elastic_network_interface(3)"
name: "vm-ec2-rest-elastic_network_interface"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-elastic_network_interface/"
description: "VM::EC2::REST::elastic_network_interface"
---

<h2>NAME VM::EC2::REST::elastic_network_interface - Create and manage Elastic Network Interfaces</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods create and manage Elastic Network Interfaces (ENI). Once created, an ENI can be attached to instances and/or be associated with a public IP address. ENIs can only be used in conjunction with VPC instances.</p>
<p>Implemented: <br/> AttachNetworkInterface <br/> CreateNetworkInterface <br/> DeleteNetworkInterface <br/> DescribeNetworkInterfaceAttribute <br/> DescribeNetworkInterfaces <br/> DetachNetworkInterface <br/> ModifyNetworkInterfaceAttribute <br/> ResetNetworkInterfaceAttribute</p>
<p>Unimplemented: <br/> (none)</p> <h3>$interface = $ec2-&gt;create_network_interface($subnet_id)</h3> <h3>$interface = $ec2-&gt;create_network_interface(%args)</h3>
<p>This method creates an elastic network interface (ENI). If only a single argument is provided, it is treated as the ID of the VPC subnet to associate with the ENI. If multiple arguments are provided, they are treated as -arg=&gt;value parameter pairs.</p>
<p>Arguments:</p>
<p>The -subnet_id argument is mandatory. Others are optional.</p>

<pre> -subnet_id           --  ID of the VPC subnet to associate with the network
                           interface (mandatory)
 -private_ip_address  --  The primary private IP address of the network interface,
                           or a reference to an array of private IP addresses. In the
                           latter case, the first element of the array becomes the
                           primary address, and the subsequent ones become secondary
                           addresses. If no private IP address is specified, one will
                           be chosen for you. See below for more information on this
                           parameter.
 -private_ip_addresses -- Same as -private_ip_address, for readability.
 -secondary_ip_address_count -- An integer requesting this number of secondary IP
                          addresses to be allocated automatically. If present, 
                          cannot provide any secondary addresses explicitly.
 -description          -- Description of this ENI.
 -security_group_id    -- Array reference or scalar containing IDs of the security
                           group(s) to assign to this interface.
</pre>
<p>You can assign multiple IP addresses to the interface explicitly, or by allowing EC2 to choose addresses within the designated subnet automatically. The following examples demonstrate the syntax:</p>

<pre> # one primary address, chosen explicitly
 -private_ip_address =&gt; '192.168.0.12'
 # one primary address and two secondary addresses, chosen explicitly
 -private_ip_address =&gt; ['192.168.0.12','192.168.0.200','192.168.0.201'] 
 # one primary address chosen explicitly, and two secondaries chosen automatically
 -private_ip_address =&gt; ['192.168.0.12','auto','auto']
 # one primary address chosen explicitly, and two secondaries chosen automatically (another syntax)
 -private_ip_address =&gt; ['192.168.0.12',2]
 # one primary address chosen automatically, and two secondaries chosen automatically
 -private_ip_address =&gt; [auto,2]
</pre>
<p>You cannot assign some secondary addresses explicitly and others automatically on the same ENI. If you provide no -private_ip_address parameter at all, then a single private IP address will be chosen for you (the same as -private_ip_address=&gt;'auto').</p>
<p>The return value is a VM::EC2::NetworkInterface object</p> <h3>$result = $ec2-&gt;delete_network_interface($network_interface_id);</h3> <h3>$result = $ec2-&gt;delete_network_interface(-network_interface_id =&gt; $id);</h3>
<p>Deletes the specified network interface. Returns a boolean indicating success of the delete operation.</p> <h3>@ifs = $ec2-&gt;describe_network_interfaces(@interface_ids)</h3> <h3>@ifs = $ec2-&gt;describe_network_interfaces(\%filters)</h3> <h3>@ifs = $ec2-&gt;describe_network_interfaces(-network_interface_id=&gt;\@interface_ids,-filter=&gt;\%filters)</h3>
<p>Return a list of elastic network interfaces as VM::EC2::VPC::NetworkInterface objects. You may restrict the list by passing a list of network interface IDs, a hashref of filters or by using the full named-parameter form.</p>
<p>Optional arguments:</p>

<pre> -network_interface_id    A single network interface ID or an arrayref to
                           a list of IDs.
 -filter                  A hashref for filtering on tags and other attributes.
</pre>
<p>The list of valid filters can be found at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeNetworkInterfaces.html.</p> <h3>@data = $ec2-&gt;describe_network_interface_attribute($network_id,$attribute)</h3>
<p>This method returns network interface attributes. Only one attribute can be retrieved at a time. The following is the list of attributes that can be retrieved:</p>

<pre> description           -- hashref
 groupSet              -- hashref
 sourceDestCheck       -- hashref
 attachment            -- hashref
</pre>
<p>These values can be retrieved more conveniently from the VM::EC2::NetworkInterface object, so there is no attempt to parse the results of this call into Perl objects.</p> <h3>$boolean = $ec2-&gt;modify_network_interface_attribute($interface_id,-$attribute_name=&gt;$value)</h3>
<p>This method changes network interface attributes. Only one attribute can be set per call The following is the list of attributes that can be set:</p>

<pre> -description             -- interface description
 -security_group_id       -- single security group ID or arrayref to a list of group ids
 -source_dest_check       -- boolean; if false enables packets to be forwarded, and is necessary
                               for NAT and other router tasks
 -delete_on_termination   -- [$attachment_id=&gt;$delete_on_termination]; Pass this a two-element
                               array reference consisting of the attachment ID and a boolean 
                               indicating whether deleteOnTermination should be enabled for
                               this attachment.
</pre> <h3>$boolean = $ec2-&gt;reset_network_interface_attribute($interface_id =&gt; $attribute_name)</h3>
<p>This method resets the named network interface attribute to its default value. Only one attribute can be reset per call. The AWS documentation is not completely clear on this point, but it appears that the only attribute that can be reset using this method is:</p>

<pre> source_dest_check       -- Turns on source destination checking
</pre>
<p>For consistency with modify_network_interface_attribute, you may specify attribute names with or without a leading dash, and using either under_score or mixedCase naming:</p>

<pre> $ec2-&gt;reset_network_interface_atribute('eni-12345678' =&gt; 'source_dest_check');
 $ec2-&gt;reset_network_interface_atribute('eni-12345678' =&gt; '-source_dest_check');
 $ec2-&gt;reset_network_interface_atribute('eni-12345678' =&gt; sourceDestCheck);
</pre> <h3>$attachmentId = $ec2-&gt;attach_network_interface($network_interface_id,$instance_id,$device_index)</h3> <h3>$attachmentId = $ec2-&gt;attach_network_interface(-network_interface_id =&gt; $id, -instance_id =&gt; $id, -device_index =&gt; $index)</h3>
<p>This method attaches a network interface to an instance using the indicated device index. You can use instance and network interface IDs, or VM::EC2::Instance and VM::EC2::NetworkInterface objects. You may use an integer for -device_index, or use the strings &quot;eth0&quot;, &quot;eth1&quot; etc.</p>
<p>Required arguments:</p>

<pre> -network_interface_id ID of the network interface to attach.
 -instance_id          ID of the instance to attach the interface to.
 -device_index         Network device number to use (e.g. 0 for eth0).
</pre>
<p>On success, this method returns the attachmentId of the new attachment (not a VM::EC2::NetworkInterface::Attachment object, due to an AWS API inconsistency).</p>
<p>Note that it may be more convenient to attach and detach network interfaces via methods in the VM::EC2::Instance and VM::EC2::NetworkInterface objects:</p>

<pre> $instance-&gt;attach_network_interface($interface=&gt;'eth0');
 $interface-&gt;attach($instance=&gt;'eth0');
</pre> <h3>$boolean = $ec2-&gt;detach_network_interface($attachment_id [,$force])</h3>
<p>This method detaches a network interface from an instance. Both the network interface and instance are specified using their attachmentId. If the $force flag is present, and true, then the detachment will be forced even if the interface is in use.</p>
<p>Note that it may be more convenient to attach and detach network interfaces via methods in the VM::EC2::Instance and VM::EC2::NetworkInterface objects:</p>

<pre> $instance-&gt;detach_network_interface($interface);
 $interface-&gt;detach();
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
