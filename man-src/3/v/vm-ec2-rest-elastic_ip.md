---
title: "VM::EC2::REST::elastic_ip(3)"
name: "vm-ec2-rest-elastic_ip"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-elastic_ip/"
description: "VM::EC2::REST::elastic_ip"
---

<h2>NAME VM::EC2::REST::elastic_ip - Allocate, attach and delete elastic IP addresses</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':standard';</code></pre><h2>METHODS</h2>
<p>The methods in this section allow you to allocate elastic IP addresses, attach them to instances, and delete them. See VM::EC2::ElasticAddress.</p>
<p>Implemented: <br/> AllocateAddress <br/> AssociateAddress <br/> DescribeAddresses <br/> DissociateAddress <br/> ReleaseAddress</p>
<p>Unimplemented: <br/> (none)</p> <h3>@addr = $ec2-&gt;describe_addresses(@public_ips)</h3> <h3>@addr = $ec2-&gt;describe_addresses(-public_ip=&gt;\@addr,-allocation_id=&gt;\@id,-filter-&gt;\%filters)</h3>
<p>Queries AWS for a list of elastic IP addresses already allocated to you. All arguments are optional:</p>

<pre> -public_ip     -- An IP address (in dotted format) or an arrayref of
                   addresses to return information about.
 -allocation_id -- An allocation ID or arrayref of such IDs. Only 
                   applicable to VPC addresses.
 -filter        -- A hashref of tag=&gt;value pairs to filter the response
                   on.
</pre>
<p>The list of applicable filters can be found at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeAddresses.html.</p>
<p>This method returns a list of VM::EC2::ElasticAddress.</p> <h3>$address_info = $ec2-&gt;allocate_address([-vpc=&gt;1])</h3>
<p>Request an elastic IP address. Pass -vpc=&gt;1 to allocate a VPC elastic address. The return object is a VM::EC2::ElasticAddress.</p> <h3>$boolean = $ec2-&gt;release_address($addr)</h3>
<p>Release an elastic IP address. For non-VPC addresses, you may provide either an IP address string, or a VM::EC2::ElasticAddress. For VPC addresses, you must obtain a VM::EC2::ElasticAddress first (e.g. with describe_addresses) and then pass that to the method.</p> <h3>$result = $ec2-&gt;associate_address($elastic_addr =&gt; $instance_id)</h3>
<p>Associate an elastic address with an instance id. Both arguments are mandatory. If you are associating a VPC elastic IP address with the instance, the result code will indicate the associationId. Otherwise it will be a simple perl truth value (&quot;1&quot;) if successful, undef if false.</p>
<p>If this is an ordinary EC2 Elastic IP address, the first argument may either be an ordinary string (xx.xx.xx.xx format) or a VM::EC2::ElasticAddress object. However, if it is a VPC elastic IP address, then the argument must be a VM::EC2::ElasticAddress as returned by <b>describe_addresses()</b>. The reason for this is that the allocationId must be retrieved from the object in order to use in the call.</p> <h3>$bool = $ec2-&gt;disassociate_address($elastic_addr)</h3>
<p>Disassociate an elastic address from whatever instance it is currently associated with, if any. The result will be true if disassociation was successful.</p>
<p>If this is an ordinary EC2 Elastic IP address, the argument may either be an ordinary string (xx.xx.xx.xx format) or a VM::EC2::ElasticAddress object. However, if it is a VPC elastic IP address, then the argument must be a VM::EC2::ElasticAddress as returned by <b>describe_addresses()</b>. The reason for this is that the allocationId must be retrieved from the object in order to use in the call.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
