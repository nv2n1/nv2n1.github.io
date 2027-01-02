---
title: "VM::EC2::Instance(3)"
name: "vm-ec2-instance"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance/"
description: "VM::EC2::Instance – Object describing an Amazon EC2 instance"
---

<p>VM::EC2::Instance – Object describing an Amazon EC2 instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2      = VM::EC2-&gt;new(...);
  $instance = $ec2-&gt;describe_instances(-instance_id=&gt;'i-12345');
  $instanceId    = $instance-&gt;instanceId;
  $ownerId       = $instance-&gt;ownerId;
  $reservationId = $instance-&gt;reservationId;
  $imageId       = $instance-&gt;imageId;
  $state         = $instance-&gt;instanceState;
  @groups        = $instance-&gt;groups;
  $private_ip    = $instance-&gt;privateIpAddress;
  $public_ip     = $instance-&gt;ipAddress;
  $private_dns   = $instance-&gt;privateDnsName;
  $public_dns    = $instance-&gt;dnsName;
  $time          = $instance-&gt;launchTime;
  $status        = $instance-&gt;current_status;
  $tags          = $instance-&gt;tags;
  $stateChange = $instance-&gt;start();
  $stateChange = $instance-&gt;stop();
  $stateChange = $instance-&gt;reboot();
  $stateChange = $instance-&gt;terminate();
  $seconds       = $instance-&gt;up_time;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 instance, and is returned by VM::EC2-&gt;<b>describe_instances()</b>. In addition to methods to query the instance's attributes, there are methods that allow you to manage the instance's lifecycle, including start, stopping, and terminating it.</p>
<p>Note that the information about security groups and reservations that is returned by <b>describe_instances()</b> is copied into each instance before returning it, so there is no concept of a &quot;reservation set&quot; in this interface.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> instanceId     -- ID of this instance.
 imageId        -- ID of the image used to launch this instance.
 instanceState  -- The current state of the instance at the time
                   that describe_instances() was called, as a
                   VM::EC2::Instance::State object. Also
                   see the status() method, which re-queries EC2 for
                   the current state of the instance. States are
                   represented in strings as  &quot;terminated&quot;, &quot;running&quot;, 
                   &quot;stopped&quot;, &quot;stopping&quot;,and &quot;shutting-down&quot;.
 privateDnsName -- The private DNS name assigned to the instance within
                   Amazon's EC2 network. This element is defined only
                   for running instances.
 dnsName        -- The public DNS name assigned to the instance, defined
                   only for running instances.
 reason         -- Reason for the most recent state transition, 
                   if applicable.
 keyName        -- Name of the associated key pair, if applicable.
 keyPair        -- The VM::EC2::KeyPair object, derived from the keyName
 amiLaunchIndex -- The AMI launch index, which can be used to find
                   this instance within the launch group.
 productCodes   -- A list of product codes that apply to this instance.
 instanceType   -- The instance type, such as &quot;t1.micro&quot;. CHANGEABLE.
 launchTime     -- The time the instance launched.
 placement      -- The placement of the instance. Returns a
                   VM::EC2::Instance::Placement object, which when used
                   as a string is equal to the instance's
                   availability zone.
 availabilityZone -- Same as placement.
 kernelId       -- ID of the instance's kernel. CHANGEABLE.
 ramdiskId      -- ID of the instance's RAM disk. CHANGEABLE.
 platform       -- Platform of the instance, either &quot;windows&quot; or empty.
 monitoring     -- State of monitoring for the instance. One of 
                   &quot;disabled&quot;, &quot;enabled&quot;, or &quot;pending&quot;. CHANGEABLE:
                   pass true or &quot;enabled&quot; to turn on monitoring. Pass
                   false or &quot;disabled&quot; to turn it off.
 subnetId       -- The Amazon VPC subnet ID in which the instance is 
                   running, for Virtual Private Cloud instances only.
 vpcId          -- The Virtual Private Cloud ID for VPC instances.
 privateIpAddress -- The private (internal Amazon) IP address assigned
                   to the instance.
 ipAddress      -- The public IP address of the instance.
 sourceDestCheck -- Whether source destination checking is enabled on
                   this instance. This returns a Perl boolean rather than
                   the string &quot;true&quot;. This method is used in conjunction
                   with VPC NAT functionality. See the Amazon VPC User
                   Guide for details. CHANGEABLE.
 networkInterfaceSet -- Return list of VM::EC2::ElasticNetworkInterface objects
                   attached to this instance.
 iamInstanceProfile -- The IAM instance profile (IIP) associated with this instance.
 ebsOptimized       -- True if instance is optimized for EBS I/O.
 groupSet       -- List of VM::EC2::Group objects indicating the VPC
                   security groups in which this instance resides. Not to be
                   confused with groups(), which returns the security groups
                   of non-VPC instances. 
 stateReason    -- A VM::EC2::Instance::State::Reason object which
                   indicates the reason for the instance's most recent
                   state change. See http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-ItemType-StateReasonType.html
 architecture   -- The architecture of the image. Either &quot;i386&quot; or &quot;x86_64&quot;.
 rootDeviceType -- The type of the root device used by the instance. One of &quot;ebs&quot;
                   or &quot;instance-store&quot;.
 rootDeviceName -- The name of the the device used by the instance, such as /dev/sda1.
                   CHANGEABLE.
 blockDeviceMapping -- The block device mappings for the instance, represented
                   as a list of L&lt;VM::EC2::BlockDevice::Mapping&gt; objects.
 instanceLifeCycle -- &quot;spot&quot; if this instance is a spot instance, otherwise empty.
 spotInstanceRequestId -- The ID of the spot instance request, if applicable.
 virtualizationType -- Either &quot;paravirtual&quot; or &quot;hvm&quot;.
 clientToken    -- The idempotency token provided at the time of the AMI launch,
                   if any.
 hypervisor     -- The instance's hypervisor type, either &quot;ovm&quot; or &quot;xen&quot;.
 userData       -- User data passed to instance at launch. CHANGEABLE.
 disableApiTermination -- True if the instance is protected from termination
                   via the console or command-line APIs. CHANGEABLE.
 instanceInitiatedShutdownBehavior -- Action to take when the instance calls
                   shutdown or halt. One of &quot;stop&quot; or &quot;terminate&quot;. CHANGEABLE.
 sriovNetSupport -- Specifies whether enhanced networking is enabled.  &quot;simple&quot; if so.
 tagSet         -- Tags for the instance as a hashref. CHANGEABLE via add_tags()
                   and delete_tags().
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p>

<pre> print &quot;ready for production\n&quot; if $image-&gt;tags-&gt;{Released};
</pre>
<p>All methods return read-only values except for those marked CHANGEABLE in the list above. For these, you can change the instance attribute on stopped instances by invoking the method with an appropriate new value. For example, to change the instance type from &quot;t1.micro&quot; to &quot;m1.small&quot;, you can do this:</p>

<pre> my @tiny_instances = $ec2-&gt;describe_instances(-filter=&gt;{'instance-type'=&gt;'t1.micro'});
 for my $i (@tiny_instances) {
    next unless $i-&gt;instanceState eq 'stopped';
    $i-&gt;instanceType('m1.small') or die $ec2-&gt;error;
 }
</pre>
<p>When you attempt to change an attribute of an instance, the method will return true on success, false on failure. On failure, the detailed error messages can be recovered from the VM::EC2 object's <b>error()</b> method.</p> <h2>LIFECYCLE METHODS</h2>
<p>In addition, the following convenience functions are provided</p> <h3>$state = $instance-&gt;current_status</h3>
<p>This method queries AWS for the instance's current state and returns it as a VM::EC2::Instance::State object. This enables you to poll the instance until it is in the desired state:</p>

<pre> while ($instance-&gt;current_status eq 'pending') { sleep 5 }
</pre> <h3>$state = $instance-&gt;current_state</h3>
<p>An alias for <b>current_status()</b>.</p> <h3>$state_change = $instance-&gt;start([$wait])</h3>
<p>This method will start the current instance and returns a VM::EC2::Instance::State::Change object that can be used to monitor the status of the instance. By default the method returns immediately, but you can pass a true value as an argument in order to pause execution until the instance is in the &quot;running&quot; state.</p>
<p>Here's a polling example:</p>

<pre>  $state = $instance-&gt;start;
  while ($state-&gt;status eq 'pending') { sleep 5 }
</pre>
<p>Here's an example that will pause until the instance is running:</p>

<pre>  $instance-&gt;start(1);
</pre>
<p>Attempting to start an already running instance, or one that is in transition, will throw a fatal error.</p> <h3>$state_change = $instance-&gt;stop([$wait])</h3>
<p>This method is similar to <b>start()</b>, except that it can be used to stop a running instance.</p> <h3>$state_change = $instance-&gt;terminate([$wait])</h3>
<p>This method is similar to <b>start()</b>, except that it can be used to terminate an instance. It can only be called on instances that are either &quot;running&quot; or &quot;stopped&quot;.</p> <h3>$state_change = $instance-&gt;<b>reboot()</b></h3>
<p>Reboot the instance. Rebooting doesn't occur immediately; instead the request is queued by the Amazon system and may be satisfied several minutes later. For this reason, there is no &quot;wait&quot; argument.</p> <h3>$seconds = $instance-&gt;<b>up_time()</b></h3>
<p>Return the number of seconds since the instance was launched. Note that this includes time that the instance was either in the &quot;running&quot; or &quot;stopped&quot; state.</p> <h3>$result = $instance-&gt;associate_address($elastic_address)</h3>
<p>Associate an elastic address with this instance. If you are associating a VPC elastic IP address with the instance, the result code will indicate the associationId. Otherwise it will be a simple perl truth value (&quot;1&quot;) if successful, undef if false.</p>
<p>In the case of an ordinary EC2 Elastic IP address, the first argument may either be an ordinary string (xx.xx.xx.xx format) or a VM::EC2::ElasticAddress object. However, if it is a VPC elastic IP address, then the argument must be a VM::EC2::ElasticAddress as returned by <b>describe_addresses()</b>. The reason for this is that the allocationId must be retrieved from the object in order to use in the call.</p> <h3>$bool = $instance-&gt;disassociate_address</h3>
<p>Disassociate an elastic IP address from this instance. if any. The result will be true if disassociation was successful. Note that for a short period of time (up to a few minutes) after disassociation, the instance will have no public IP address and will be unreachable from the internet.</p> <h3>@list = $instance-&gt;network_interfaces</h3>
<p>Return the network interfaces attached to this instance as a set of VM::EC2::NetworkInterface objects (VPC only).</p> <h3>$instance-&gt;refresh</h3>
<p>This method will refresh the object from AWS, updating all values to their current ones. You can call it after starting an instance in order to get its IP address. Note that <b>refresh()</b> is called automatically for you if you call <b>start()</b>, <b>stop()</b> or <b>terminate()</b> with a true $wait argument.</p> <h3>$text = $instance-&gt;console_output</h3>
<p>Return the console output of the instance as a VM::EC2::ConsoleOutput object. This object can be treated as a string, or as an object with methods</p> <h2>CREATING IMAGES</h2>
<p>The <b>create_image()</b> method provides a handy way of creating and registering an AMI based on the current state of the instance. All currently-associated block devices will be snapshotted and associated with the image.</p>
<p>Note that this operation can take a long time to complete. You may follow its progress by calling the returned image object's <b>current_status()</b> method.</p> <h3>create_image($name [,$description])</h3>
<p>$imageId = $instance-&gt;create_image($name [,$description])</p> <h3>create_image(name,description,no_reboot)</h3>
<p>$imageId = $instance-&gt;create_image(-name=&gt;$name,-description=&gt;$description,-no_reboot=&gt;$boolean)</p>
<p>Create an image from this instance and return a VM::EC2::Image object. The instance must be in the &quot;stopped&quot; or &quot;running&quot; state. In the latter case, Amazon will stop the instance, create the image, and then restart it unless the -no_reboot argument is provided.</p>
<p>Arguments:</p>

<pre> -name           Name for the image that will be created. (required)
 -description    Description of the new image.
 -no_reboot      If true, don't reboot the instance.
</pre>
<p>In the unnamed argument version you can provide the name and optionally the description of the resulting image.</p> <h3>$boolean = $instance-&gt;confirm_product_code($product_code)</h3>
<p>Return true if this instance is associated with the given product code.</p> <h2>VOLUME MANAGEMENT</h2> <h3>$attachment = $instance-&gt;attach_volume($volume_id,$device)</h3> <h3>$attachment = $instance-&gt;attach_volume(-volume_id=&gt;$volume_id,-device=&gt;$device)</h3>
<p>Attach volume $volume_id to this instance using virtual device $device. Both arguments are required. The result is a VM::EC2::BlockDevice::Attachment object which you can monitor by calling <b>current_status()</b>:</p>

<pre>    my $a = $instance-&gt;attach_volume('vol-12345'=&gt;'/dev/sdg');
    while ($a-&gt;current_status ne 'attached') {
       sleep 2;
    }
    print &quot;volume is ready to go\n&quot;;
</pre> <h3>$attachment = $instance-&gt;detach_volume($vol_or_device)</h3> <h3>$attachment = $instance-&gt;detach_volume(-volume_id =&gt; $volume_id -device =&gt; $device, -force =&gt; $force);</h3>
<p>Detaches the specified volume. In the single-argument form, you may provide either a volume or a device name. In the named-argument form, you may provide both the volume and the device as a check that you are detaching exactly the volume you think you are.</p>
<p>Optional arguments:</p>

<pre> -volume_id      -- ID of the instance to detach from.
 -device         -- How the device is exposed to the instance.
 -force          -- Force detachment, even if previous attempts were
                    unsuccessful.
</pre>
<p>The result is a VM::EC2::BlockDevice::Attachment object which you can monitor by calling <b>current_status()</b>:</p>

<pre>    my $a = $instance-&gt;detach_volume('/dev/sdg');
    while ($a-&gt;current_status ne 'detached') {
       sleep 2;
    }
    print &quot;volume is ready to go\n&quot;;
</pre> <h2>NETWORK INTERFACE MANAGEMENT</h2> <h3>$attachment_id = $instance-&gt;attach_network_interface($interface_id =&gt; $device)</h3> <h3>$attachment_id = $instance-&gt;attach_network_interface(-network_interface_id=&gt;$id, -device_index =&gt; $device)</h3>
<p>This method attaches a network interface to the current instance using the indicated device index. You can use either an elastic network interface ID, or a VM::EC2::NetworkInterface object. You may use an integer for -device_index, or use the strings &quot;eth0&quot;, &quot;eth1&quot; etc.</p>
<p>Required arguments:</p>

<pre> -network_interface_id ID of the network interface to attach.
 -device_index         Network device number to use (e.g. 0 for eth0).
</pre>
<p>On success, this method returns the attachmentId of the new attachment (not a VM::EC2::NetworkInterface::Attachment object, due to an AWS API inconsistency).</p> <h3>$boolean = $instance-&gt;detach_network_interface($interface_id [,$force])</h3>
<p>This method detaches a network interface from the current instance. If a true second argument is provided, then the detachment will be forced, even if the interface is in use.</p>
<p>On success, this method returns a true value.</p> <h2>ACCESSING INSTANCE METADATA</h2> <h3>$meta = $instance-&gt;metadata</h3>
<p><b>For use on running EC2 instances only:</b> This method returns a VM::EC2::Instance::Metadata object that will return information about the currently running instance using the HTTP:// metadata fields described at http://docs.amazonwebservices.com/AWSEC2/latest/UserGuide/index.html?instancedata-data-categories.html. This is usually fastest way to get runtime information on the current instance.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the instanceId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::BlockDevice VM::EC2::Instance::State VM::EC2::Instance::State::Reason VM::EC2::Instance::Metadata VM::EC2::Instance::Placement VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
