---
title: "VM::EC2::NetworkInterface(3)"
name: "vm-ec2-networkinterface"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-networkinterface/"
description: "VM::EC2::NetworkInterface – Object describing an Amazon Elastic Network Interface (ENI)"
---

<p>VM::EC2::NetworkInterface – Object describing an Amazon Elastic Network Interface (ENI)</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  my $ec2 = VM::EC2-&gt;new(...);
  my $interface = $ec2-&gt;describe_network_interfaces('eni-12345');
  print $interface-&gt;subNetId,"\n",
        $interface-&gt;description,"\n",
        $interface-&gt;vpcId,"\n",
        $interface-&gt;status,"\n",
        $interface-&gt;privateIpAddress,"\n",
        $interface-&gt;macAddress,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object provides access to information about Amazon Elastic Network Interface objects, which are used in conjunction with virtual private cloud (VPC) instances to create multi-homed web servers, routers, firewalls, and so forth.</p>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> networkInterfaceId       -- The ID of this ENI
 subnetId                 -- The ID of the subnet this ENI belongs to
 vpcId                    -- The ID of the VPC this ENI belongs to
 ownerId                  -- Owner of the ENI
 status                   -- ENI status, one of &quot;available&quot; or &quot;in-use&quot;
 privateIpAddress         -- Primary private IP address of the ENI
 privateDnsName           -- Primary private DNS name of the ENI
                             as a set of VM::EC2::Group objects.
 attachment               -- Information about the attachment of this ENI to
                             an instance, as a VM::EC2::NetworkInterface::Attachment
                             object.
 association              -- Information about the association of this ENI with
                             an elastic public IP address.
 privateIpAddresses       -- List of private IP addresses assigned to this ENI,
                             as a list of VM::EC2::NetworkInterface::PrivateIpAddress
                             objects.
 availabilityZone         -- Availability zone for this ENI as a VM::EC2::AvailabilityZone
                             object.
 macAddress               -- MAC address for this interface.
</pre>
<p>In addition, this object supports the following convenience methods:</p>

<pre> resetAttributes()          -- Return attributes to their default states. Currently only
                               sets the SourceDestCheck value to true.
 description([$new_value])  -- Description of the ENI. Pass a single argument to set a new
                               description
 sourceDestCheck([$boolean])-- Boolean value. If true, prevent this ENI from
                               forwarding packets between subnets. Value can optionally
                               be set
 security_groups([@new_groups]) -- List of security groups this ENI belongs to. Pass a
                               list of new security groups to change this value.
 delete_on_termination([$boolean])
                            -- Whether the deleteOnTermination flag is set for the current
                               attachment. Pass a boolean value to change the value.
</pre> <h2>Attaching to an instance</h2>
<p>The following methods allow the interface to be attached to, and detached from, instances.</p> <h3>$attachment_id = $interface-&gt;attach($instance_id =&gt; $device)</h3> <h3>$attachment_id = $interfacee-&gt;attach(-instance_id =&gt; $id, -device_index =&gt; $device)</h3>
<p>This method attaches the network interface an instance using the the indicated device index. You can provide either an instance ID, or a VM::EC2::Instance object. You may use an integer for -device_index, or use the strings &quot;eth0&quot;, &quot;eth1&quot; etc.</p>
<p>Required arguments:</p>

<pre> -instance_id          ID of the instance to attach to.
 -device_index         Network device number to use (e.g. 0 for eth0).
</pre>
<p>On success, this method returns the attachmentId of the new attachment (not a VM::EC2::NetworkInterface::Attachment object, due to an AWS API inconsistency).</p> <h3>$boolean = $interface-&gt;detach([$force])</h3>
<p>This method detaches the network interface from whatever instance it is currently attached to. If a true argument is provided, then the detachment will be forced, even if the interface is in use.</p>
<p>On success, this method returns a true value.</p> <h2>Adding IP addresses</h2> <h3>$result = $interface-&gt;assign_private_ip_addresses(@addresses)</h3> <h3>$result = $interface-&gt;assign_private_ip_addresses(%args)</h3>
<p>Assign one or more secondary private IP addresses to the network interface. You can either set the addresses explicitly, or provide a count of secondary addresses, and let Amazon select them for you.</p>
<p>In the list argument form, pass a list of desired IP addresses, or a count of the number of addresses to select for you:</p>

<pre> $interface-&gt;assign_private_ip_addresses(3);  # three automatic addresses
 $interface-&gt;assign_private_ip_addresses('192.168.0.10','192.168.0.11');
</pre>
<p>Required arguments:</p>

<pre> -private_ip_address      One or more secondary IP addresses, as a scalar string
 -private_ip_addresses    or array reference. (The two arguments are equivalent).
</pre>
<p>Optional arguments:</p>

<pre> -allow_reassignment      If true, allow assignment of an IP address is already in
                          use by another network interface or instance.
</pre>
<p>The following are valid arguments to -private_ip_address:</p>

<pre> -private_ip_address =&gt; '192.168.0.12'                    # single address
 -private_ip_address =&gt; ['192.168.0.12','192.168.0.13]    # multiple addresses
 -private_ip_address =&gt; 3                                 # autoselect three addresses
</pre>
<p>The mixed form of address, such as ['192.168.0.12','auto'] is not allowed in this call.</p>
<p>On success, this method returns true.</p> <h3>$result = $interface-&gt;unassign_private_ip_addresses(@addresses)</h3> <h3>$result = $interface-&gt;unassign_private_ip_addresses(-private_ip_address =&gt; \@addresses)</h3>
<p>Unassign one or more secondary private IP addresses from the network interface.</p>
<p>In the list argument form, pass a list of desired IP addresses to unassign.</p>

<pre> $interface-&gt;assign_private_ip_addresses('192.168.0.10','192.168.0.11');
</pre>
<p>In the named argument form, use:</p>

<pre> -private_ip_address      One or more secondary IP addresses, as a scalar string
 -private_ip_addresses    or array reference. (The two arguments are equivalent).
</pre>
<p>The following are valid arguments to -private_ip_address:</p>

<pre> -private_ip_address =&gt; '192.168.0.12'                    # single address
 -private_ip_address =&gt; ['192.168.0.12','192.168.0.13]    # multiple addresses
</pre>
<p>On success, this method returns true.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the networkInterfaceId</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::NetworkInterface VM::EC2::NetworkInterface::Attachment VM::EC2::NetworkInterface::Association</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
