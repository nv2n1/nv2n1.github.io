---
title: "VM::EC2::REST::spot_instance(3)"
name: "vm-ec2-rest-spot_instance"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-spot_instance/"
description: "VM::EC2::REST::spot_instance"
---

<h2>NAME VM::EC2::REST::spot_instance - Request spot instances and manipulate spot data feed subscriptions</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':misc';</code></pre><h2>METHODS</h2>
<p>These methods allow you to request spot instances and manipulate spot data feed subscriptions.</p>
<p>Implemented: <br/> CancelSpotInstanceRequests <br/> CreateSpotDatafeedSubscription <br/> DeleteSpotDatafeedSubscription <br/> DescribeSpotDatafeedSubscription <br/> DescribeSpotInstanceRequests <br/> DescribeSpotPriceHistory <br/> RequestSpotInstances</p>
<p>Unimplemented: <br/> (none)</p> <h3>$subscription = $ec2-&gt;create_spot_datafeed_subscription($bucket,$prefix)</h3>
<p>This method creates a spot datafeed subscription. Provide the method with the name of an S3 bucket associated with your account, and a prefix to be appended to the files written by the datafeed. Spot instance usage logs will be written into the requested bucket, and prefixed with the desired prefix.</p>
<p>If no prefix is specified, it defaults to &quot;SPOT_DATAFEED_&quot;;</p>
<p>On success, a VM::EC2::Spot::DatafeedSubscription object is returned;</p>
<p>Only one datafeed is allowed per account;</p> <h3>$boolean = $ec2-&gt;<b>delete_spot_datafeed_subscription()</b></h3>
<p>This method delete's the current account's spot datafeed subscription, if any. It takes no arguments.</p>
<p>On success, it returns true.</p> <h3>$subscription = $ec2-&gt;<b>describe_spot_datafeed_subscription()</b></h3>
<p>This method describes the current account's spot datafeed subscription, if any. It takes no arguments.</p>
<p>On success, a VM::EC2::Spot::DatafeedSubscription object is returned;</p> <h3>@spot_price_history = $ec2-&gt;describe_spot_price_history(@filters)</h3>
<p>This method applies the specified filters to spot instances and returns a list of instances, timestamps and their price at the indicated time. Each spot price history point is represented as a VM::EC2::Spot::PriceHistory object.</p>
<p>Option arguments are:</p>

<pre> -start_time      Start date and time of the desired history
                  data, in the form yyyy-mm-ddThh:mm:ss (GMT).
                  The Perl DateTime module provides a convenient
                  way to create times in this format.
 -end_time        End date and time of the desired history
                  data.
 -instance_type   The instance type, e.g. &quot;m1.small&quot;, can be
                  a scalar value or an arrayref.
 -product_description  The product description. One of &quot;Linux/UNIX&quot;,
                  &quot;SUSE Linux&quot;  or &quot;Windows&quot;. Can be a scalar value
                  or an arrayref.
 -availability_zone A single availability zone, such as &quot;us-east-1a&quot;.
 -max_results     Maximum number of rows to return in a single
                  call.
 -next_token      Specifies the next set of results to return; used
                  internally.
 -filter          Hashref containing additional filters to apply,
</pre>
<p>The following filters are recognized: &quot;instance-type&quot;, &quot;product-description&quot;, &quot;spot-price&quot;, &quot;timestamp&quot;, &quot;availability-zone&quot;. The '*' and '?' wildcards can be used in filter values, but numeric comparison operations are not supported by the Amazon API. Note that wildcards are not generally allowed in the standard options. Hence if you wish to get spot price history in all availability zones in us-east, this will work:</p>

<pre> $ec2-&gt;describe_spot_price_history(-filter=&gt;{'availability-zone'=&gt;'us-east*'})
</pre>
<p>but this will return an invalid parameter error:</p>

<pre> $ec2-&gt;describe_spot_price_history(-availability_zone=&gt;'us-east*')
</pre>
<p>If you specify -max_results, then the list of history objects returned may not represent the complete result set. In this case, the method <b>more_spot_prices()</b> will return true. You can then call <b>describe_spot_price_history()</b> repeatedly with no arguments in order to retrieve the remainder of the results. When there are no more results, <b>more_spot_prices()</b> will return false.</p>

<pre> my @results = $ec2-&gt;describe_spot_price_history(-max_results       =&gt; 20,
                                                 -instance_type     =&gt; 'm1.small',
                                                 -availability_zone =&gt; 'us-east*',
                                                 -product_description=&gt;'Linux/UNIX');
 print_history(\@results);
 while ($ec2-&gt;more_spot_prices) {
    @results = $ec2-&gt;describe_spot_price_history
    print_history(\@results);
 }
</pre> <h3>@requests = $ec2-&gt;request_spot_instances(%args)</h3>
<p>This method will request one or more spot instances to be launched when the current spot instance run-hour price drops below a preset value and terminated when the spot instance run-hour price exceeds the value.</p>
<p>On success, will return a series of VM::EC2::Spot::InstanceRequest objects, one for each instance specified in -instance_count.</p>
<dl> 
<dt>Required arguments:</dt> 
<dd> <pre>  -spot_price        The desired spot price, in USD.
  -image_id          ID of an AMI to launch
  -instance_type     Type of the instance(s) to launch, such as &quot;m1.small&quot;
    </pre> </dd> 
<dt>Optional arguments:</dt> 
<dd> <pre>  -instance_count    Maximum number of instances to launch (default 1)
  -type              Spot instance request type; one of &quot;one-time&quot; or &quot;persistent&quot;
  -valid_from        Date/time the request becomes effective, in format
                       yyyy-mm-ddThh:mm:ss. Default is immediately.
  -valid_until       Date/time the request expires, in format 
                       yyyy-mm-ddThh:mm:ss. Default is to remain in
                       effect indefinitely.
  -launch_group      Name of the launch group. Instances in the same
                       launch group are started and terminated together.
                       Default is to launch instances independently.
  -availability_zone_group  If specified, all instances that are given
                       the same zone group name will be launched into the 
                       same availability zone. This is independent of
                       the -availability_zone argument, which specifies
                       a particular availability zone.
  -key_name          Name of the keypair to use
  -security_group_id Security group ID to use for this instance.
                     Use an arrayref for multiple group IDs
  -security_group    Security group name to use for this instance.
                     Use an arrayref for multiple values.
  -user_data         User data to pass to the instances. Do NOT base64
                     encode this. It will be done for you.
  -availability_zone The availability zone you want to launch the
                     instance into. Call $ec2-&gt;regions for a list.
  -zone              Short version of -availability_aone.
  -placement_group   An existing placement group to launch the
                     instance into. Applicable to cluster instances
                     only.
  -placement_tenancy Specify 'dedicated' to launch the instance on a
                     dedicated server. Only applicable for VPC
                     instances.
  -kernel_id         ID of the kernel to use for the instances,
                     overriding the kernel specified in the image.
  -ramdisk_id        ID of the ramdisk to use for the instances,
                     overriding the ramdisk specified in the image.
  -block_devices     Specify block devices to map onto the instances,
                     overriding the values specified in the image.
                     See run_instances() for the syntax of this argument.
  -block_device_mapping  Alias for -block_devices.
  -network_interfaces  Same as the -network_interfaces option in run_instances().
  -monitoring        Pass a true value to enable detailed monitoring.
  -subnet            The ID of the Amazon VPC subnet in which to launch the
                      spot instance (VPC only).
  -subnet_id         deprecated
  -addressing_type   Deprecated and undocumented, but present in the
                       current EC2 API documentation.
  -iam_arn           The Amazon resource name (ARN) of the IAM Instance Profile (IIP)
                       to associate with the instances.
  -iam_name          The name of the IAM instance profile (IIP) to associate with the
                       instances.
  -ebs_optimized     If true, request an EBS-optimized instance (certain
                       instance types only).
    </pre> </dd>
</dl> <h3>@requests = $ec2-&gt;cancel_spot_instance_requests(@request_ids)</h3>
<p>This method cancels the pending requests. It does not terminate any instances that are already running as a result of the requests. It returns a list of VM::EC2::Spot::InstanceRequest objects, whose fields will be unpopulated except for spotInstanceRequestId and state.</p> <h3>@requests = $ec2-&gt;describe_spot_instance_requests(@spot_instance_request_ids)</h3> <h3>@requests = $ec2-&gt;describe_spot_instance_requests(\%filters)</h3> <h3>@requests = $ec2-&gt;describe_spot_instance_requests(-spot_instance_request_id=&gt;\@ids,-filter=&gt;\%filters)</h3>
<p>This method will return information about current spot instance requests as a list of VM::EC2::Spot::InstanceRequest objects.</p>
<p>Optional arguments:</p>

<pre> -spot_instance_request_id   -- Scalar or arrayref of request Ids.
 -filter                     -- Tags and other filters to apply.
</pre>
<p>There are many filters available, described fully at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/index.html?ApiReference-ItemType-SpotInstanceRequestSetItemType.html:</p>

<pre>    availability-zone-group
    create-time
    fault-code
    fault-message
    instance-id
    launch-group
    launch.block-device-mapping.delete-on-termination
    launch.block-device-mapping.device-name
    launch.block-device-mapping.snapshot-id
    launch.block-device-mapping.volume-size
    launch.block-device-mapping.volume-type
    launch.group-id
    launch.image-id
    launch.instance-type
    launch.kernel-id
    launch.key-name
    launch.monitoring-enabled
    launch.ramdisk-id
    launch.network-interface.network-interface-id
    launch.network-interface.device-index
    launch.network-interface.subnet-id
    launch.network-interface.description
    launch.network-interface.private-ip-address
    launch.network-interface.delete-on-termination
    launch.network-interface.group-id
    launch.network-interface.group-name
    launch.network-interface.addresses.primary
    product-description
    spot-instance-request-id
    spot-price
    state
    status-code
    status-message
    tag-key
    tag-value
    tag:&lt;key&gt;
    type
    launched-availability-zone
    valid-from
    valid-until
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
