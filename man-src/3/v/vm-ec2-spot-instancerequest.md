---
title: "VM::EC2::Spot::InstanceRequest(3)"
name: "vm-ec2-spot-instancerequest"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-spot-instancerequest/"
description: "VM::EC2::Spot::InstanceRequest – Object describing an Amazon EC2 spot instance request"
---

<p>VM::EC2::Spot::InstanceRequest – Object describing an Amazon EC2 spot instance request</p> <h2>SYNOPSIS</h2>
<pre><code>See "SPOT INSTANCES" in VM::EC2.</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 spot instance request, which is returned by VM::EC2-&gt;<b>request_spot_instances()</b> and VM::EC2-&gt;<b>describe_spot_instance_requests()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> spotInstanceRequestId       -- ID of this spot instance request
 spotPrice   -- The maximum hourly price for any spot
                instance launched under this request,
                in USD.
 type        -- The spot instance request type, one of
                'one-time' or 'persistent'.
 state       -- The state of this request, one of 'open',
                'closed', 'fulfilled', 'cancelled' or 'failed'.
 fault       -- Fault code for the request, if any, an
                instance of VM::EC2::Error.
 status      -- The status code and status message describing the
                Spot Instance request.
 validFrom   -- Start date and time of the request.
 validUntil  -- Date and time that the request expires.
 launchGroup -- Launch group of the instances run under this request.
                Instances in the same launch group are launched
                and terminated together.
 launchedAvailabilityZone -- Availability zone of launched instance.
 availabilityZoneGroup -- Availability zone group of the instances
                run under this request. Instances in the same
                availability zone group will always be launched
                into the same availability zone.
 launchSpecification -- Additional information for launching
                instances, represented as a VM::EC2::Spot::LaunchSpecificaton
                object.
 instanceId  -- The instance ID, if an instance has been launched as a 
                result of this request.
 createTime  -- The time and date when the spot instance request was
                created.
 productDescription -- The product description associated with this spot
                instance request.
</pre> <h2>Convenience Methods</h2>
<p>This class supports the standard tagging interface. In addition it provides the following convenience method:</p> <h3>$instance = $request-&gt;instance</h3>
<p>If an instance was launched as a result of this request, the <b>instance()</b> method will return the corresponding VM::EC2::Instance object.</p> <h3>$state = $request-&gt;current_status</h3>
<p>Refreshes the request information and returns its status as a VM::EC2::Spot::Status. This will string interpolate as the status code, such as &quot;fulfilled&quot;. You may also call its object methods to get the time of the last update and full message.</p> <h3>$state = $request-&gt;current_state</h3>
<p>Refreshes the request information and returns its state, such as &quot;open&quot;.</p> <h3>$request-&gt;refresh</h3>
<p>Refreshes the request information.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Spot::LaunchSpecification VM::EC2::Error</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
