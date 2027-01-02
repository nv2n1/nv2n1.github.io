---
title: "VM::EC2::REST::internet_gateway(3)"
name: "vm-ec2-rest-internet_gateway"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-internet_gateway/"
description: "VM::EC2::REST::internet_gateway"
---

<h2>NAME VM::EC2::REST::internet_gateway - Create, associate and delete Internet Gateway objects</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc'</code></pre><h2>METHODS</h2>
<p>These methods provide methods for creating, associating and deleting Internet Gateway objects.</p>
<p>Implemented: <br/> AttachInternetGateway <br/> CreateInternetGateway <br/> DeleteInternetGateway <br/> DescribeInternetGateways <br/> DetachInternetGateway</p>
<p>Unimplemented: <br/> (none)</p> <h3>$gateway = $ec2-&gt;<b>create_internet_gateway()</b></h3>
<p>This method creates a new Internet gateway. It takes no arguments and returns a VM::EC2::VPC::InternetGateway object. Gateways are initially independent of any VPC, but later can be attached to one or more VPCs using <b>attach_internet_gateway()</b>.</p> <h3>$success = $ec2-&gt;delete_internet_gateway($internet_gateway_id)</h3> <h3>$success = $ec2-&gt;delete_internet_gateway(-internet_gateway_id=&gt;$id)</h3>
<p>This method deletes the indicated internet gateway. It may be called with a single argument corresponding to the route table's ID, or using the named form with argument -internet_gateway_id.</p> <h3>@gateways = $ec2-&gt;describe_internet_gateways(@gateway_ids)</h3> <h3>@gateways = $ec2-&gt;describe_internet_gateways(\%filters)</h3> <h3>@gateways = $ec2-&gt;describe_internet_gateways(-internet_gateway_id=&gt;\@ids, -filter =&gt;\$filters)</h3>
<p>This method describes all or some of the internet gateways available to you. You may use the filter to restrict the search to a particular type of internet gateway using one or more of the filters described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeInternetGateways.html.</p>
<p>Some of the commonly used filters are:</p>

<pre> attachment.vpc-id       ID of one of the VPCs the gateway is attached to
 attachment.state        State of the gateway, always &quot;available&quot;
 tag:&lt;key&gt;               Value of a tag
</pre>
<p>On success this method returns a list of VM::EC2::VPC::InternetGateway objects.</p> <h3>$boolean = $ec2-&gt;attach_internet_gateway($internet_gateway_id,$vpc_id)</h3> <h3>$boolean = $ec2-&gt;attach_internet_gateway(-internet_gateway_id =&gt; $id, -vpc_id =&gt; $id)</h3>
<p>This method attaches an internet gateway to a VPC. You can use internet gateway and VPC IDs, or their corresponding VM::EC2::VPC::InternetGateway and VM::EC2::VPC objects.</p>
<p>Required arguments:</p>

<pre> -internet_gateway_id ID of the network interface to attach.
 -vpc_id              ID of the instance to attach the interface to.
</pre>
<p>On success, this method a true value.</p>
<p>Note that it may be more convenient to attach and detach gateways via methods in the VM::EC2::VPC and VM::EC2::VPC::Gateway objects.</p>

<pre> $vpc-&gt;attach_internet_gateway($gateway);
 $gateway-&gt;attach($vpc);
</pre> <h3>$boolean = $ec2-&gt;detach_internet_gateway($internet_gateway_id,$vpc_id)</h3> <h3>$boolean = $ec2-&gt;detach_internet_gateway(-internet_gateway_id =&gt; $id, -vpc_id =&gt; $id)</h3>
<p>This method detaches an internet gateway to a VPC. You can use internet gateway and VPC IDs, or their corresponding VM::EC2::VPC::InternetGateway and VM::EC2::VPC objects.</p>
<p>Required arguments:</p>

<pre> -internet_gateway_id ID of the network interface to detach.
 -vpc_id              ID of the VPC to detach the gateway from.
</pre>
<p>On success, this method a true value.</p>
<p>Note that it may be more convenient to detach and detach gateways via methods in the VM::EC2::VPC and VM::EC2::VPC::Gateway objects.</p>

<pre> $vpc-&gt;detach_internet_gateway($gateway);
 $gateway-&gt;detach($vpc);
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
