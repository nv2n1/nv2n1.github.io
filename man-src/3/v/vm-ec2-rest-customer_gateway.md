---
title: "VM::EC2::REST::customer_gateway(3)"
name: "vm-ec2-rest-customer_gateway"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-customer_gateway/"
description: "VM::EC2::REST::customer_gateway"
---

<h2>NAME VM::EC2::REST::customer_gateway - Control customer gateways for AWS VPNs</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods control customer gateways for AWS VPNs.</p>
<p>Implemented: <br/> CreateCustomerGateway <br/> DeleteCustomerGateway <br/> DescribeCustomerGateways</p>
<p>Unimplemented: <br/> (none)</p> <h3>@gtwys = $ec2-&gt;describe_customer_gateways(-customer_gateway_id=&gt;\@ids, -filter =&gt;\%filters)</h3> <h3>@gtwys = $ec2-&gt;describe_customer_gateways(\@customer_gateway_ids)</h3> <h3>@gtwys = $ec2-&gt;describe_customer_gateways(%filters)</h3>
<p>Provides information on VPN customer gateways.</p>
<p>Returns a series of VM::EC2::VPC::CustomerGateway objects.</p>
<p>Optional parameters are:</p>

<pre> -customer_gateway_id    ID of the gateway(s) to return information on. 
                         This can be a string scalar, or an arrayref.
 -filter                 Tags and other filters to apply.
</pre>
<p>The filter argument is a hashreference in which the keys are the filter names, and the values are the match strings. Some filters accept wildcards.</p>
<p>There are a number of filters, which are listed in full at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeCustomerGateways.html</p>
<p>Here is a alpha-sorted list of filter names: bgp-asn, customer-gateway-id, ip-address, state, type, tag-key, tag-value, tag:key</p> <h3>$cust_gtwy = $ec2-&gt;create_customer_gateway(-type =&gt;$type, -ip_address=&gt;$ip, -bgp_asn =&gt;$asn)</h3>
<p>Provides information to AWS about a VPN customer gateway device. The customer gateway is the appliance at the customer end of the VPN connection (compared to the virtual private gateway, which is the device at the AWS side of the VPN connection).</p>
<p>Arguments:</p>

<pre> -ip_address     -- The IP address of the customer gateway appliance
 -bgp_asn        -- The Border Gateway Protocol (BGP) Autonomous System Number
                    (ASN) of the customer gateway
 -type           -- Optional as there is only currently (2012-06-15 API) only
                    one type (ipsec.1)
 -ip             -- Alias for -ip_address
</pre>
<p>Returns a VM::EC2::VPC::CustomerGateway object on success.</p> <h3>$success = $ec2-&gt;delete_customer_gateway(-customer_gateway_id=&gt;$id)</h3> <h3>$success = $ec2-&gt;delete_customer_gateway($id)</h3>
<p>Deletes a VPN customer gateway. You must delete the VPN connection before deleting the customer gateway.</p>
<p>Arguments:</p>

<pre> -customer_gateway_id     -- The ID of the customer gateway to delete
</pre>
<p>Returns true on successful deletion.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
