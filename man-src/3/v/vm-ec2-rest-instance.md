---
title: "VM::EC2::REST::instance(3)"
name: "vm-ec2-rest-instance"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-instance/"
description: "VM::EC2::REST::instance – VM::EC2 methods for controlling instances"
---

<p>VM::EC2::REST::instance – VM::EC2 methods for controlling instances</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':standard';</code></pre><h2>METHODS</h2>
<p>The methods in this section allow you to retrieve information about EC2 instances, launch new instances, control the instance lifecycle (e.g. starting and stopping them), and fetching the console output from instances.</p>
<p>Implemented: <br/> ConfirmProductInstance <br/> DescribeInstanceAttribute <br/> DescribeInstances <br/> DescribeInstanceStatus <br/> ModifyInstanceAttribute <br/> RebootInstances <br/> ResetInstanceAttribute <br/> RunInstances <br/> StartInstances <br/> StopInstances <br/> TerminateInstances</p>
<p>Unimplemented: <br/> (none)</p>
<p>The primary object manipulated by these methods is VM::EC2::Instance. Please see the VM::EC2::Instance manual page for additional methods that allow you to attach and detach volumes, modify an instance's attributes, and convert instances into images.</p> <h3>@instances = $ec2-&gt;describe_instances(@instance_ids)</h3> <h3>@instances = $ec2-&gt;describe_instances(\%filters)</h3> <h3>@instances = $ec2-&gt;describe_instances(-instance_id=&gt;\@ids,-filter=&gt;\%filters)</h3>
<p>Return a series of VM::EC2::Instance objects. Optional arguments are:</p>

<pre> -instance_id     ID of the instance(s) to return information on. 
                  This can be a string scalar, or an arrayref.
 -filter          Tags and other filters to apply.
</pre>
<p>The filter argument is a hashreference in which the keys are the filter names, and the values are the match strings. Some filters accept wildcards.</p>
<p>A typical filter example:</p>

<pre>  $ec2-&gt;describe_instances(
    -filter        =&gt; {'block-device-mapping.device-name'=&gt;'/dev/sdh',
                       'architecture'                    =&gt; 'i386',
                       'tag:Role'                        =&gt; 'Server'
                      });
</pre>
<p>You may omit the -filter argument name if there are no other arguments:</p>

<pre>  $ec2-&gt;describe_instances({'block-device-mapping.device-name'=&gt;'/dev/sdh',
                            'architecture'                    =&gt; 'i386',
                             'tag:Role'                        =&gt; 'Server'});
</pre>
<p>There are a large number of filters, which are listed in full at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeInstances.html.</p>
<p>Here is a alpha-sorted list of filter names: architecture, availability-zone, block-device-mapping.attach-time, block-device-mapping.delete-on-termination, block-device-mapping.device-name, block-device-mapping.status, block-device-mapping.volume-id, client-token, dns-name, group-id, group-name, hypervisor, image-id, instance-id, instance-lifecycle, instance-state-code, instance-state-name, instance-type, instance.group-id, instance.group-name, ip-address, kernel-id, key-name, launch-index, launch-time, monitoring-state, owner-id, placement-group-name, platform, private-dns-name, private-ip-address, product-code, ramdisk-id, reason, requester-id, reservation-id, root-device-name, root-device-type, source-dest-check, spot-instance-request-id, state-reason-code, state-reason-message, subnet-id, tag-key, tag-value, tag:key, virtualization-type, vpc-id.</p>
<p>Note that the objects returned from this method are the instances themselves, and not a reservation set. The reservation ID can be retrieved from each instance by calling its <b>reservationId()</b> method.</p> <h3>@i = $ec2-&gt;run_instances($ami_id)</h3> <h3>@i = $ec2-&gt;run_instances(-image_id=&gt;$id,%other_args)</h3>
<p>This method will provision and launch one or more instances given an AMI ID. If successful, the method returns a series of VM::EC2::Instance objects.</p>
<p>If called with a single argument this will be interpreted as the AMI to launch, and all other arguments will take their defaults. Otherwise, the arguments will be taken as a -parameter=&gt;$argument list.</p>
<dl> 
<dt>Required arguments:</dt> 
<dd> <pre>  -image_id       ID of an AMI to launch
    </pre> </dd> 
<dt>Optional arguments:</dt> 
<dd> <pre>  -min_count         Minimum number of instances to launch [1]
  -max_count         Maximum number of instances to launch [1]
  -key_name          Name of the keypair to use
  -security_group_id Security group ID to use for this instance.
                     Use an arrayref for multiple group IDs
  -security_group    Security group name to use for this instance.
                     Use an arrayref for multiple values.
  -user_data         User data to pass to the instances. Do NOT base64
                     encode this. It will be done for you.
  -instance_type     Type of the instance to use. See below for a
                     list.
  -availability_zone The availability zone you want to launch the
                     instance into. Call $ec2-&gt;regions for a list.
  -zone              Short version of -availability_aone.
  -placement_zone    Deprecated version of -availability_zone.
  -placement_group   An existing placement group to launch the
                     instance into. Applicable to cluster instances
                     only.
  -tenancy           Specify 'dedicated' to launch the instance on a
                     dedicated server. Only applicable for VPC
                     instances.
  -kernel_id         ID of the kernel to use for the instances,
                     overriding the kernel specified in the image.
  -ramdisk_id        ID of the ramdisk to use for the instances,
                     overriding the ramdisk specified in the image.
  -block_devices     Specify block devices to map onto the instances,
                     overriding the values specified in the image.
                     See below for the syntax of this argument.
  -block_device_mapping  Alias for -block_devices.
  -monitoring        Pass a true value to enable detailed monitoring.
  -subnet_id         ID of the subnet to launch the instance
                     into. Only applicable for VPC instances.
  -termination_protection  Pass true to lock the instance so that it
                     cannot be terminated using the API. Use
                     modify_instance() to unset this if youu wish to
                     terminate the instance later.
  -disable_api_termination -- Same as above.
  -shutdown_behavior Pass &quot;stop&quot; (the default) to stop the instance
                     and save its disk state when &quot;shutdown&quot; is called
                     from within the instance. Stopped instances can
                     be restarted later. Pass &quot;terminate&quot; to
                     instead terminate the instance and discard its
                     state completely.
  -instance_initiated_shutdown_behavior -- Same as above.
  -private_ip_address Assign the instance to a specific IP address
                     from a VPC subnet (VPC only).
  -client_token      Unique identifier that you can provide to ensure
                     idempotency of the request. You can use
                     $ec2-&gt;token() to generate a suitable identifier.
                     See http://docs.amazonwebservices.com/AWSEC2/
                         latest/UserGuide/Run_Instance_Idempotency.html
  -network_interfaces  A single network interface specification string
                     or a list of them as an array reference (VPC only).
                     These are described in more detail below.
                     
  -iam_arn           The Amazon resource name (ARN) of the IAM Instance Profile (IIP)
                       to associate with the instances.
  -iam_name          The name of the IAM instance profile (IIP) to associate with the
                       instances.
  -ebs_optimized     Boolean. If true, create an EBS-optimized instance
                     (valid only for certain instance types.
    </pre> </dd> 
<dt>Instance types</dt> 
<dd>The following is the list of instance types currently allowed by Amazon:  <pre>   m1.small   c1.medium  m2.xlarge   cc1.4xlarge  cg1.4xlarge  t1.micro
   m1.large   c1.xlarge  m2.2xlarge   
   m1.xlarge             m2.4xlarge
    </pre> </dd> 
<dt>Block device syntax</dt> 
<dd>The syntax of -block_devices is identical to what is used by the ec2-run-instances command-line tool. Borrowing from the manual page of that tool: <p>The format is '&lt;device&gt;=&lt;block-device&gt;', where 'block-device' can be one of the following:</p>  <pre>    - 'none': indicates that a block device that would be exposed at the
       specified device should be suppressed. For example: '/dev/sdb=none'
          
     - 'ephemeral[0-3]': indicates that the Amazon EC2 ephemeral store
       (instance local storage) should be exposed at the specified device.
       For example: '/dev/sdc=ephemeral0'.
     - 'vol-12345678': A volume ID will attempt to attach the given volume to the
       instance, contingent on volume state and availability zone.
     - 'none': Suppress this block device, even if it is mapped in the AMI.
          
     - '[&lt;snapshot-id&gt;][:&lt;size&gt;[:&lt;delete-on-termination&gt;[:&lt;volume-type&gt;[:&lt;iops&gt;]]]]': 
       indicates that an Amazon EBS volume, created from the specified Amazon EBS
       snapshot, should be exposed at the specified device. The following
       combinations are supported:
          
         - '&lt;snapshot-id&gt;': the ID of an Amazon EBS snapshot, which must
           be owned by or restorable by the caller. May be left out if a
           &lt;size&gt; is specified, creating an empty Amazon EBS volume of
           the specified size.
          
         - '&lt;size&gt;': the size (GiBs) of the Amazon EBS volume to be
           created. If a snapshot was specified, this may not be smaller
           than the size of the snapshot itself.
          
         - '&lt;delete-on-termination&gt;': indicates whether the Amazon EBS
            volume should be deleted on instance termination. If not
            specified, this will default to 'true' and the volume will be
            deleted.
         - '&lt;volume-type&gt;': The volume type. One of &quot;standard&quot;, &quot;gp2&quot; or &quot;io1&quot;.
            &quot;gp2&quot; is the new general purpose SSD type.
         - '&lt;iops&gt;': The number of I/O operations per second (IOPS) that
           the volume supports. A number between 100 to 4000. Only valid
           for volumes of type &quot;io1&quot;.
          
         Examples: -block_devices =&gt; '/dev/sdb=snap-7eb96d16'
                   -block_devices =&gt; '/dev/sdc=snap-7eb96d16:80:false'
                   -block_devices =&gt; '/dev/sdd=:120'
                   -block_devices =&gt; '/dev/sdc=:120:true:io1:500'
    </pre> <p>To provide multiple mappings, use an array reference. In this example, we launch two 'm1.small' instance in which /dev/sdb is mapped to ephemeral storage and /dev/sdc is mapped to a new 100 G EBS volume:</p>  <pre> @i=$ec2-&gt;run_instances(-image_id  =&gt; 'ami-12345',
                        -min_count =&gt; 2,
                        -block_devices =&gt; ['/dev/sdb=ephemeral0',
                                           '/dev/sdc=:100:true']
    )
    </pre> </dd> 
<dt>Network interface syntax</dt> 
<dd>Each instance has a single primary network interface and private IP address that is ordinarily automatically assigned by Amazon. When you are running VPC instances, however, you can add additional elastic network interfaces (ENIs) to the instance and add secondary private IP addresses to one or more of these ENIs. ENIs can exist independently of instances, and be detached and reattached in much the same way as EBS volumes. This is explained in detail at http://docs.amazonwebservices.com/AWSEC2/latest/UserGuide/using-instance-addressing.html. <p>The network configuration can be specified using the -network_interface parameter:</p>  <pre> -network_interfaces =&gt; ['eth0=10.10.0.12:subnet-1234567:sg-1234567:true:My Custom Eth0',
                         'eth1=10.10.1.12,10.10.1.13:subnet-999999:sg-1234567:true:My Custom Eth1']
 or
 -network_interfaces =&gt; ['eth0=10.10.0.12:subnet-1234567:sg-1234567:true:My Custom Eth0:true']
    </pre> <p>The format is '&lt;device&gt;=&lt;specification&gt;'. The device is an ethernet interface name such as eth0, eth1, eth2, etc. The specification has up to five fields, each separated by the &quot;:&quot; character. All fields are optional and can be left blank. If missing, AWS will choose a default.</p>  <pre>  10.10.1.12,10.10.1.13:subnet-999999:sg-1234567:true:My Custom Eth1
    </pre> <p><b>1. IP address(es)</b>: A single IP address in standard dot form, or a list of IP addresses separated by commas. The first address in the list will become the primary private IP address for the interface. Subsequent addresses will become secondary private addresses. You may specify &quot;auto&quot; or leave the field blank to have AWS choose an address automatically from within the subnetwork. To allocate several secondary IP addresses and have AWS pick the addresses automatically, give the count of secondary addresses you wish to allocate as an integer following the primary IP address. For example, &quot;auto,3&quot; will allocate an automatic primary IP address and three automatic secondary addresses, while &quot;10.10.1.12,3&quot; will force the primary address to be 10.10.1.12 and create three automatic secondary addresses.</p> <p><b>2. Subnetwork ID</b>: The ID of the VPC subnetwork in which the ENI resides. An instance may have several ENIs associated with it, and each ENI may be attached to a different subnetwork.</p> <p><b>3. Security group IDs</b>: A comma-delimited list of the security group IDs to associate with this ENI.</p> <p><b>4. DeleteOnTerminate</b>: True if this ENI should be automatically deleted when the instance terminates.</p> <p><b>5. Description</b>: A human-readable description of the ENI.</p> <p><b>6. Associate Public Address</b>: Indicates whether to assign a public IP address to the ENI on an instance in a VPC. Can only be specified as true when a single network interface of device index 0 is created. Defaults to true when launching in a Default VPC.</p> <p>As an alternative syntax, you may specify the ID of an existing ENI in lieu of the primary IP address and other fields. The ENI will be attached to the instance if its permissions allow:</p>  <pre> -network_interfaces =&gt; 'eth0=eni-123456'
    </pre> </dd> 
<dt>Return value</dt> 
<dd>On success, this method returns a list of VM::EC2::Instance objects. If called in a scalar context AND only one instance was requested, it will return a single instance object (rather than returning a list of size one which is then converted into numeric &quot;1&quot;, as would be the usual Perl behavior). <p>Note that this behavior is different from the Amazon API, which returns a ReservationSet. In this API, ask the instances for the the reservation, owner, requester, and group information using <b>reservationId()</b>, <b>ownerId()</b>, <b>requesterId()</b> and <b>groups()</b> methods.</p> </dd> 
<dt>Tips</dt> 
<dd>1. If you have a VM::EC2::Image object returned from <br/> <b>Describe_images()</b>, you may run it using <b>run_instances()</b>:  <pre> my $image = $ec2-&gt;describe_images(-image_id  =&gt; 'ami-12345');
 $image-&gt;run_instances( -min_count =&gt; 10,
                        -block_devices =&gt; ['/dev/sdb=ephemeral0',
                                           '/dev/sdc=:100:true']
    )
    </pre> <p>2. It may take a short while for a newly-launched instance to be <br/> returned by <b>describe_instances()</b>. You may need to sleep for 1-2 seconds <br/> before <b>current_status()</b> returns the correct value.</p> <p>3. Each instance object has a <b>current_status()</b> method which will <br/> return the current run state of the instance. You may poll this <br/> method to wait until the instance is running:</p>  <pre>   my $instance = $ec2-&gt;run_instances(...);
   sleep 1;
   while ($instance-&gt;current_status ne 'running') {
      sleep 5;
   }
    </pre> <p>4. The utility method <b>wait_for_instances()</b> will wait until all <br/> passed instances are in the 'running' or other terminal state.</p>  <pre>   my @instances = $ec2-&gt;run_instances(...);
   $ec2-&gt;wait_for_instances(@instances);
    </pre> </dd>
</dl> <h3>@s = $ec2-&gt;start_instances(@instance_ids)</h3> <h3>@s = $ec2-&gt;start_instances(-instance_id=&gt;\@instance_ids)</h3>
<p>Start the instances named by @instance_ids and return one or more VM::EC2::Instance::State::Change objects.</p>
<p>To wait for the all the instance ids to reach their final state (&quot;running&quot; unless an error occurs), call <b>wait_for_instances()</b>.</p>
<p>Example:</p>

<pre>    # find all stopped instances
    @instances = $ec2-&gt;describe_instances(-filter=&gt;{'instance-state-name'=&gt;'stopped'});
    # start them
    $ec2-&gt;start_instances(@instances)
    # pause till they are running (or crashed)
    $ec2-&gt;wait_for_instances(@instances)
</pre>
<p>You can also start an instance by calling the object's <b>start()</b> method:</p>

<pre>    $instances[0]-&gt;start('wait');  # start instance and wait for it to
                                   # be running
</pre>
<p>The objects returned by calling <b>start_instances()</b> indicate the current and previous states of the instance. The previous state is typically &quot;stopped&quot; and the current state is usually &quot;pending.&quot; This information is only current to the time that the <b>start_instances()</b> method was called. To get the current run state of the instance, call its <b>status()</b> method:</p>

<pre>  die &quot;ouch!&quot; unless $instances[0]-&gt;current_status eq 'running';
</pre> <h3>@s = $ec2-&gt;stop_instances(@instance_ids)</h3> <h3>@s = $ec2-&gt;stop_instances(-instance_id=&gt;\@instance_ids,-force=&gt;1)</h3>
<p>Stop the instances named by @instance_ids and return one or more VM::EC2::Instance::State::Change objects. In the named parameter version of this method, you may optionally provide a -force argument, which if true, forces the instance to halt without giving it a chance to run its shutdown procedure (the equivalent of pulling a physical machine's plug).</p>
<p>To wait for instances to reach their final state, call <b>wait_for_instances()</b>.</p>
<p>Example:</p>

<pre>    # find all running instances
    @instances = $ec2-&gt;describe_instances(-filter=&gt;{'instance-state-name'=&gt;'running'});
    # stop them immediately and wait for confirmation
    $ec2-&gt;stop_instances(-instance_id=&gt;\@instances,-force=&gt;1);
    $ec2-&gt;wait_for_instances(@instances);
</pre>
<p>You can also stop an instance by calling the object's <b>start()</b> method:</p>

<pre>    $instances[0]-&gt;stop('wait');  # stop first instance and wait for it to
                                  # stop completely
</pre> <h3>@s = $ec2-&gt;terminate_instances(@instance_ids)</h3> <h3>@s = $ec2-&gt;terminate_instances(-instance_id=&gt;\@instance_ids)</h3>
<p>Terminate the instances named by @instance_ids and return one or more VM::EC2::Instance::State::Change objects. This method will fail for any instances whose termination protection field is set.</p>
<p>To wait for the all the instances to reach their final state, call <b>wait_for_instances()</b>.</p>
<p>Example:</p>

<pre>    # find all instances tagged as &quot;Version 0.5&quot;
    @instances = $ec2-&gt;describe_instances({'tag:Version'=&gt;'0.5'});
    # terminate them
    $ec2-&gt;terminate_instances(@instances);
</pre>
<p>You can also terminate an instance by calling its <b>terminate()</b> method:</p>

<pre>    $instances[0]-&gt;terminate;
</pre> <h3>@s = $ec2-&gt;reboot_instances(@instance_ids)</h3> <h3>@s = $ec2-&gt;reboot_instances(-instance_id=&gt;\@instance_ids)</h3>
<p>Reboot the instances named by @instance_ids and return one or more VM::EC2::Instance::State::Change objects.</p>
<p>To wait for the all the instances to reach their final state, call <b>wait_for_instances()</b>.</p>
<p>You can also reboot an instance by calling its <b>terminate()</b> method:</p>

<pre>    $instances[0]-&gt;reboot;
</pre> <h3>$boolean = $ec2-&gt;confirm_product_instance($instance_id,$product_code,$callback)</h3> <h3>$boolean = $ec2-&gt;confirm_product_instance(-instance_id=&gt;$instance_id,-product_code=&gt;$product_code,-cb=&gt;$callback)</h3>
<p>Return &quot;true&quot; if the instance indicated by $instance_id is associated with the given product code.</p> <h3>$meta = VM::EC2-&gt;instance_metadata</h3> <h3>$meta = $ec2-&gt;instance_metadata</h3>
<p><b>For use on running EC2 instances only:</b> This method returns a VM::EC2::Instance::Metadata object that will return information about the currently running instance using the HTTP:// metadata fields described at http://docs.amazonwebservices.com/AWSEC2/latest/UserGuide/index.html?instancedata-data-categories.html. This is usually fastest way to get runtime information on the current instance.</p>
<p>Note that this method can be called as either an instance or a class method.</p> <h3>@data = $ec2-&gt;describe_instance_attribute($instance_id,$attribute,$callback)</h3>
<p>This method returns instance attributes. Only one attribute can be retrieved at a time. The following is the list of attributes that can be retrieved:</p>

<pre> instanceType                      -- scalar
 kernel                            -- scalar
 ramdisk                           -- scalar
 userData                          -- scalar
 disableApiTermination             -- scalar
 instanceInitiatedShutdownBehavior -- scalar
 rootDeviceName                    -- scalar
 blockDeviceMapping                -- list of hashref
 sourceDestCheck                   -- scalar
 groupSet                          -- list of scalar
 productCodes                      -- list of hashref
 ebsOptimized                      -- scalar
 sriovNetSupport                   -- scalar
</pre>
<p>All of these values can be retrieved more conveniently from the VM::EC2::Instance object returned from <b>describe_instances()</b>, so there is no attempt to parse the results of this call into Perl objects. Therefore, some of the attributes, in particular 'blockDeviceMapping' will be returned as raw hashrefs.</p> <h3>$boolean = $ec2-&gt;modify_instance_attribute($instance_id,-$attribute_name=&gt;$value)</h3>
<p>This method changes instance attributes. It can only be applied to stopped instances. The following is the list of attributes that can be set:</p>

<pre> -instance_type           -- type of instance, e.g. &quot;m1.small&quot;
 -kernel                  -- kernel id
 -ramdisk                 -- ramdisk id
 -user_data               -- user data
 -termination_protection  -- true to prevent termination from the console
 -disable_api_termination -- same as the above
 -shutdown_behavior       -- &quot;stop&quot; or &quot;terminate&quot;
 -instance_initiated_shutdown_behavior -- same as above
 -root_device_name        -- root device name
 -source_dest_check       -- enable NAT (VPC only)
 -group_id                -- VPC security group
 -block_devices           -- Specify block devices to change 
                             deleteOnTermination flag
 -block_device_mapping    -- Alias for -block_devices
 -ebs_optimization        -- EBS Optimization
 -sriov_net_support       -- Enhanced networking support
</pre>
<p>Only one attribute can be changed in a single request. For example:</p>

<pre>  $ec2-&gt;modify_instance_attribute('i-12345',-kernel=&gt;'aki-f70657b2');
</pre>
<p>The result code is true if the attribute was successfully modified, false otherwise. In the latter case, $ec2-&gt;<b>error()</b> will provide the error message.</p>
<p>The ability to change the deleteOnTermination flag for attached block devices is not documented in the official Amazon API documentation, but appears to work. The syntax is:</p>
<p># turn on deleteOnTermination <br/> $ec2-&gt;modify_instance_attribute(-block_devices=&gt;'/dev/sdf=v-12345') # turn off deleteOnTermination <br/> $ec2-&gt;modify_instance_attribute(-block_devices=&gt;'/dev/sdf=v-12345')</p>
<p>The syntax is slightly different from what is used by -block_devices in <b>run_instances()</b>, and is &quot;device=volumeId:boolean&quot;. Multiple block devices can be specified using an arrayref.</p> <h3>$boolean = $ec2-&gt;reset_instance_attribute($instance_id,$attribute [,$callback])</h3>
<p>This method resets an attribute of the given instance to its default value. Valid attributes are &quot;kernel&quot;, &quot;ramdisk&quot; and &quot;sourceDestCheck&quot;. The result code is true if the reset was successful.</p> <h3>@status_list = $ec2-&gt;describe_instance_status(@instance_ids);</h3> <h3>@status_list = $ec2-&gt;describe_instance_status(-instance_id=&gt;\@ids,-filter=&gt;\%filters,%other_args);</h3> <h3>@status_list = $ec2-&gt;describe_instance_status(\%filters);</h3>
<p>This method returns a list of VM::EC2::Instance::Status objects corresponding to status checks and scheduled maintenance events on the instances of interest. You may provide a list of instances to return information on, a set of filters, or both.</p>
<p>The filters are described at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeInstanceStatus.html. The brief list is:</p>
<p>availability-zone, event.code, event.description, event.not-after, event.not-before, instance-state-name, instance-state-code, system-status.status, system-status.reachability, instance-status.status, instance-status.reachability.</p>
<p>Request arguments are:</p>

<pre>  -instance_id            Scalar or array ref containing the instance ID(s) to return
                           information about (optional).
  -filter                 Filters to apply (optional).
  -include_all_instances  If true, include all instances, including those that are 
                           stopped, pending and shutting down. Otherwise, returns
                           the status of running instances only.
 -max_results             An integer corresponding to the number of instance items
                           per response (must be greater than 5).
</pre>
<p>If -max_results is specified, then the call will return at most the number of instances you requested. You may see whether there are additional results by calling <b>more_instance_status()</b>, and then retrieve the next set of results with additional call(s) to <b>describe_instance_status()</b>:</p>

<pre> my @results = $ec2-&gt;describe_instance_status(-max_results =&gt; 10);
 do_something(\@results);
 while ($ec2-&gt;more_instance_status) {
    @results = $ec2-&gt;describe_instance_status;
    do_something(\@results);
 }
</pre>
<p>NOTE: As of 29 July 2012, passing -include_all_instances causes an EC2 &quot;unknown parameter&quot; error, indicating some mismatch between the documented API and the actual one.</p> <h3>$t = $ec2-&gt;token</h3>
<p>Return a client token for use with <b>start_instances()</b>.</p> <h3>$ec2-&gt;wait_for_instances(@instances)</h3>
<p>Wait for all members of the provided list of instances to reach some terminal state (&quot;running&quot;, &quot;stopped&quot; or &quot;terminated&quot;), and then return a hash reference that maps each instance ID to its final state.</p>
<p>Typical usage:</p>

<pre> my @instances = $image-&gt;run_instances(-key_name      =&gt;'My_key',
                                       -security_group=&gt;'default',
                                       -min_count     =&gt;2,
                                       -instance_type =&gt; 't1.micro')
           or die $ec2-&gt;error_str;
 my $status = $ec2-&gt;wait_for_instances(@instances);
 my @failed = grep {$status-&gt;{$_} ne 'running'} @instances;
 print &quot;The following failed: @failed\n&quot;;
</pre>
<p>If no terminal state is reached within a set timeout, then this method returns undef and sets $ec2-&gt;<b>error_str()</b> to a suitable message. The timeout, which defaults to 10 minutes (600 seconds), can be get or set with $ec2-&gt;<b>wait_for_timeout()</b>.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
