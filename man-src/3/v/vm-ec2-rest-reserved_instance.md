---
title: "VM::EC2::REST::reserved_instance(3)"
name: "vm-ec2-rest-reserved_instance"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-reserved_instance/"
description: "VM::EC2::REST::reserved_instance"
---

<h2>NAME VM::EC2::REST::reserved_instance - Describing, purchasing and using Reserved Instances</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':misc'</code></pre><h2>METHODS</h2>
<p>These methods apply to describing, purchasing and using Reserved Instances.</p>
<p>Implemented: <br/> CancelReservedInstancesListing <br/> DescribeReservedInstances <br/> DescribeReservedInstancesListings <br/> DescribeReservedInstancesModifications <br/> DescribeReservedInstancesOfferings <br/> ModifyReservedInstances <br/> PurchaseReservedInstancesOffering <br/> CreateReservedInstancesListing</p>
<p>Unimplemented: <br/> (none)</p> <h3>@offerings = $ec2-&gt;describe_reserved_instances_offerings(@offering_ids)</h3> <h3>@offerings = $ec2-&gt;describe_reserved_instances_offerings(%args)</h3>
<p>This method returns a list of the reserved instance offerings currently available for purchase. The arguments allow you to filter the offerings according to a variety of filters.</p>
<p>All arguments are optional. If no named arguments are used, then the arguments are treated as Reserved Instance Offering IDs.</p>

<pre> -reserved_instances_offering_id  A scalar or arrayref of reserved
                                   instance offering IDs
 -instance_type                   The instance type on which the
                                   reserved instance can be used,
                                   e.g. &quot;c1.medium&quot;
 -availability_zone, -zone        The availability zone in which the
                                   reserved instance can be used.
 -product_description             The reserved instance description.
                                   Valid values are &quot;Linux/UNIX&quot;,
                                   &quot;Linux/UNIX (Amazon VPC)&quot;,
                                   &quot;Windows&quot;, and &quot;Windows (Amazon
                                   VPC)&quot;
 -instance_tenancy                The tenancy of the reserved instance
                                   offering, either &quot;default&quot; or
                                   &quot;dedicated&quot;. (VPC instances only)
 -offering_type                  The reserved instance offering type, one of
                                   &quot;Heavy Utilization&quot;, &quot;Medium Utilization&quot;,
                                   or &quot;Light Utilization&quot;.
 -filter                          A set of filters to apply.
</pre>
<p>For available filters, see http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeReservedInstancesOfferings.html.</p>
<p>The returned objects are of type VM::EC2::ReservedInstance::Offering</p>
<p>This can be combined with the Offering <b>purchase()</b> method as shown here:</p>

<pre> @offerings = $ec2-&gt;describe_reserved_instances_offerings(
          {'availability-zone'   =&gt; 'us-east-1a',
           'instance-type'       =&gt; 'c1.medium',
           'product-description' =&gt;'Linux/UNIX',
           'duration'            =&gt; 31536000,  # this is 1 year
           });
 $offerings[0]-&gt;purchase(5) and print &quot;Five reserved instances purchased\n&quot;;
</pre> <h3>$id = $ec2-&gt;purchase_reserved_instances_offering($offering_id)</h3> <h3>$id = $ec2-&gt;purchase_reserved_instances_offering(%args)</h3>
<p>Purchase one or more reserved instances based on an offering.</p>
<p>Arguments:</p>

<pre> -reserved_instances_offering_id, -id -- The reserved instance offering ID
                                         to purchase (required).
 -instance_count, -count              -- Number of instances to reserve
                                          under this offer (optional, defaults
                                          to 1).
</pre>
<p>Returns a Reserved Instances Id on success, undef on failure. Also see the <b>purchase()</b> method of VM::EC2::ReservedInstance::Offering.</p> <h3>@res_instances = $ec2-&gt;describe_reserved_instances(@res_instance_ids)</h3> <h3>@res_instances = $ec2-&gt;describe_reserved_instances(%args)</h3>
<p>This method returns a list of the reserved instances that you currently own. The information returned includes the type of instances that the reservation allows you to launch, the availability zone, and the cost per hour to run those reserved instances.</p>
<p>All arguments are optional. If no named arguments are used, then the arguments are treated as Reserved Instance IDs.</p>

<pre> -reserved_instances_id -- A scalar or arrayref of reserved
                           instance IDs
 -filter                -- A set of filters to apply.
</pre>
<p>For available filters, see http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeReservedInstances.html.</p>
<p>The returned objects are of type VM::EC2::ReservedInstance</p> <h3>$id = $ec2-&gt;modify_reserved_instances(%args)</h3>
<p>Modifies the Availability Zone, instance count, instance type, or network platform (EC2-Classic or EC2-VPC) of your Reserved Instances. The Reserved Instances to be modified must be identical, except for Availability Zone, network platform, and instance type.</p>
<p>Required arguments:</p>

<pre> -reserved_instances_id         -- The IDs of the Reserved Instances to modify
                                   Can be scalar or arrayref.
 -target_configuration          -- The configuration settings for the Reserved
                                   Instances to modify
                                   Must be a hashref or arrayref of hashes with
                                   one or more of the following values:
                                     AvailabilityZone, Platform, InstanceType
                                   The following is also REQUIRED:
                                     InstanceCount
 -id                            -- Alias for -reserved_instances_id
</pre>
<p>Returns the reserved instances modification ID string.</p> <h3>@mods = $ec2-&gt;describe_reserved_instances_modifications(@ids)</h3> <h3>@mods = $ec2-&gt;describe_reserved_instances_modifications(%args)</h3>
<p>Describes the modifications made to your Reserved Instances.</p>
<p>All arguments are optional. If no named arguments are used, then the arguments are treated as Reserved Instance Modification IDs.</p>

<pre> -reserved_instances_modification_id -- A scalar or arrayref of reserved
                                        instance modification IDs
 -filter                             -- A set of filters to apply.
 -id                                 -- Alias for -reserved_instances_modification_id
</pre>
<p>For available filters, see: http://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeReservedInstancesModifications.html</p>
<p>The returned objects are of type VM::EC2::ReservedInstance::Modification</p> <h3>@list = $ec2-&gt;describe_reserved_instances_listings(%args)</h3>
<p>Describes the account's Reserved Instance listings in the Reserved Instance Marketplace.</p>
<p>All arguments are optional. If no named arguments are used, then the arguments are treated as Reserved Instance Listing IDs.</p>

<pre> -reserved_instances_listing_id      -- A scalar or arrayref of reserved
                                        instance listing IDs
 -reserved_instances_id              -- A scalar or arrayref of reserved
                                        instance IDs 
 -filter                             -- A set of filters to apply.
</pre>
<p>For available filters, see: http://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeReservedInstancesListings.html</p>
<p>The returned objects are of type VM::EC2::ReservedInstance::Listing</p> <h3>$listing = $ec2-&gt;cancel_reserved_instances_listing(%args)</h3>
<p>Cancels the specified Reserved Instance listing in the Reserved Instance Marketplace.</p>
<p>Required arguments:</p>

<pre> -reserved_instances_listing_id    -- The ID of the Reserved Instance listing
                                      to be canceled
</pre>
<p>Returns an object of type VM::EC2::ReservedInstance::Listing</p> <h3>$listing = $ec2-&gt;create_reserved_instances_listing(%args)</h3>
<p>Creates a listing for Amazon EC2 Reserved Instances to be sold in the Reserved Instance Marketplace. Only one Reserved Instance listing may be created at a time.</p>
<p>Required arguments:</p>

<pre> -reserved_instances_id   -- The ID of the active Reserved Instance
 -instance_count          -- The number of instances to be listed in the
                             Reserved Instance Marketplace. This number
                             should be less than or equal to the instance count
                             associated with the Reserved Instance ID specified
 -price_schedules         -- hashref containing term/price pairs for months
                             the Reserved Instance has remaining in its term
                             For example, with a RI with 11 months to go:
                             { 11 =&gt; 2.5,
                                8 =&gt; 2.0,
                                5 =&gt; 1.5,
                                3 =&gt; 0.7,
                                1 =&gt; 0.1 }
                             For months 11,10,9 the price is $2.50, 8,7,6 is
                             $2.00, 5,4 is $1.50, 3,2 is $0.70 and the last
                             month is $0.10.
                             For more details, see the API docs at:
http://docs.aws.amazon.com/AWSEC2/latest/APIReference/ApiReference-query-CreateReservedInstancesListing.html
                             
 -client_token            -- Unique, case-sensitive identifier to ensure
                             idempotency of listings
</pre>
<p>Returns an object of type VM::EC2::ReservedInstance::Listing</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
