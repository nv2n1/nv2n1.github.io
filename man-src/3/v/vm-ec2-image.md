---
title: "VM::EC2::Image(3)"
name: "vm-ec2-image"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-image/"
description: "VM::EC2::Image – Object describing an Amazon Machine Image (AMI)"
---

<p>VM::EC2::Image – Object describing an Amazon Machine Image (AMI)</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  $image   = $ec2-&gt;describe_images(-image_id=&gt;'ami-12345');
  $state   = $image-&gt;imageState;
  $owner   = $image-&gt;imageOwnerId;
  $rootdev = $image-&gt;rootDeviceName;
  @devices = $image-&gt;blockDeviceMapping;
  $tags    = $image-&gt;tags;
  @instances = $image-&gt;run_instances(-min_count=&gt;10);</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon Machine Image (AMI), and is returned by VM::EC2-&gt;<b>describe_images()</b>. In addition to methods to query the image's attributes, the <b>run_instances()</b> method allows you to launch and configure EC2 instances based on the AMI.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> imageId       -- AMI ID
 imageLocation -- Location of the AMI
 imageState    -- Current state of the AMI. One of &quot;available&quot;,
                  &quot;pending&quot; or &quot;failed&quot;. Only &quot;available&quot; AMIs
                  can be launched.
 imageOwnerId  -- AWS account ID of the image owner.
 isPublic      -- Returns true if this image has public launch
                  permissions. Note that this is a Perl boolean,
                  and not the string &quot;true&quot;.
 productCodes  -- A list of product codes associated with the image.
 architecture  -- The architecture of the image.
 imageType     -- The image type (machine, kernel or RAM disk).
 kernelId      -- The kernel associated with the image.
 ramdiskId     -- The RAM disk associated with the image.
 platform      -- &quot;Windows&quot; for Windows AMIs, otherwise undef.
 sriovNetSupport -- Specifies whether enhanced networking is enabled.
                    &quot;simple&quot; if enabled.
 stateReason   -- Explanation of a &quot;failed&quot; imageState. This is
                  a VM::EC2::Instance::State::Reason
                  object.
 imageOwnerAlias -The AWS account alias (e.g. &quot;self&quot;) or AWS
                  account ID that owns the AMI.
 name          -- Name of the AMI provided during image creation.
 description   -- Description of the AMI provided during image
                  creation.
 rootDeviceType -- The root device type. One of &quot;ebs&quot; or
                  &quot;instance-store&quot;.
 rootDeviceName -- Name of the root device, e.g. &quot;/dev/sda1&quot;
 blockDeviceMapping -- List of block devices attached to this
                   image. Each element is a
                   VM::EC2::BlockDevice.
 virtualizationType -- One of &quot;paravirtual&quot; or &quot;hvm&quot;.
 hypervisor     -- One of &quot;ovm&quot; or &quot;xen&quot;
</pre>
<p>In addition, the object supports the <b>tags()</b> method described in VM::EC2::Generic:</p>

<pre> print &quot;ready for production\n&quot; if $image-&gt;tags-&gt;{Released};
</pre> <h3>@instances = $image-&gt;run_instances(%args)</h3>
<p>The <b>run_instance()</b> method will launch one or more instances based on this AMI. The method takes all the arguments recognized by VM::EC2-&gt;<b>run_instances()</b>, except for the -image_id argument. The method returns a list of VM::EC2::Instance objects, which you may monitor periodically until they are up and running.</p>
<p>All arguments are optional. See <b>run_instances()</b> in VM::EC2 for more information.</p>

<pre>  -min_count         Minimum number of instances to launch [1]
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
  -placement_zone    The availability zone you want to launch the
                     instance into. Call $ec2-&gt;regions for a list.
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
                     This can be a scalar string or an arrayref for
                     multiple mappings:
                     Example: 
                     ['/dev/sdb=ephemeral0','/dev/sdc=snap-12345:80:false']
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
</pre>
<p>Note that after launching an instance, you may need to wait a few seconds before adding tags to it or performing other operations.</p>
<p>See VM::EC2 for details.</p> <h3>$boolean = $image-&gt;make_public($public)</h3>
<p>Change the isPublic flag. Provide a true value to make the image public, a false one to make it private.</p> <h3>$state = $image-&gt;current_status</h3>
<p>Refreshes the object and then calls <b>imageState()</b> to return one of &quot;pending&quot;, &quot;available&quot; or &quot;failed.&quot; You can use this to monitor an image_creation process in progress.</p> <h3>@user_ids = $image-&gt;launchPermissions</h3>
<p>Returns a list of user IDs with launch permission for this image. Note that the AWS API calls this &quot;launchPermission&quot;, but this module makes it plural to emphasize that the result is a list.</p> <h3>@user_ids = $image-&gt;authorized_users</h3>
<p>The same as launchPermissions.</p> <h3>$boolean = $image-&gt;add_authorized_users($id1,$id2,...)</h3> <h3>$boolean = $image-&gt;remove_authorized_users($id1,$id2,...)</h3>
<p>These methods add and remove user accounts which have launch permissions for the image. The result code indicates whether the list of user IDs were successfully added or removed.</p> <h3>$boolean = $image-&gt;add_authorized_users($id1,$id2,...)</h3> <h3>$boolean = $image-&gt;remove_authorized_users($id1,$id2,...)</h3> <h3>$boolean = $image-&gt;reset_authorized_users</h3>
<p>These methods add and remove user accounts which have launch permissions for the image. The result code indicates whether the list of user IDs were successfully added or removed.</p>
<p><b>reset_authorized_users()</b> resets the list users authored to launch instances from this image to empty, effectively granting launch privileges to the owner only.</p>
<p>See also <b>authorized_users()</b>.</p> <h3>$copy = $image-&gt;copy(-region =&gt; $region, -name =&gt; $name, -description =&gt; $desc)</h3>
<p>Copies the image to another region.</p>
<p>Required arguments:</p>

<pre> -region           The region to copy to
</pre>
<p>Optional arguments:</p>

<pre> -name             The name of the image.
 -description      The description of the image.
 -client_token     Unique identifier to ensure idempotency of the request
</pre> <h3>$image-&gt;refresh</h3>
<p>This method will refresh the object from AWS, updating all values to their current ones. You can call it after tagging or otherwise changing image attributes.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the imageId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::BlockDevice VM::EC2::StateReason VM::EC2::Instance VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
