---
title: "VM::EC2::REST::ami(3)"
name: "vm-ec2-rest-ami"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-ami/"
description: "VM::EC2::REST::ami"
---

<h2>NAME VM::EC2::REST::ami - Fetch and manipulate Amazon Machine Images</h2> <h2>SYNOPSIS</h2>
<pre><code>use VM::EC2 ':standard';</code></pre><h2>METHODS</h2>
<p>These are methods that allow you to fetch and manipulate Amazon Machine Images.</p>
<p>Implemented: <br/> CopyImage <br/> CreateImage <br/> DeregisterImage <br/> DescribeImageAttribute <br/> DescribeImages <br/> ModifyImageAttribute <br/> RegisterImage <br/> ResetImageAttribute</p>
<p>Unimplemented: <br/> (none)</p> <h2>EC2 AMAZON MACHINE IMAGES</h2>
<p>The methods in this section allow you to query and manipulate Amazon machine images (AMIs). See VM::EC2::Image.</p> <h3>@i = $ec2-&gt;describe_images(@image_ids)</h3> <h3>@i = $ec2-&gt;describe_images(-image_id=&gt;\@id,-executable_by=&gt;$id, -owner=&gt;$id, -filter=&gt;\%filters)</h3>
<p>Return a series of VM::EC2::Image objects, each describing an AMI. Optional arguments:</p>

<pre> -image_id        The id of the image, either a string scalar or an
                  arrayref.
 -executable_by   Filter by images executable by the indicated user account, or
                    one of the aliases &quot;self&quot; or &quot;all&quot;.
 -owner           Filter by owner account number or one of the aliases &quot;self&quot;,
                    &quot;aws-marketplace&quot;, &quot;amazon&quot; or &quot;all&quot;.
 -filter          Tags and other filters to apply
</pre>
<p>If there are no other arguments, you may omit the -filter argument name and call <b>describe_images()</b> with a single hashref consisting of the search filters you wish to apply.</p>
<p>The full list of image filters can be found at: http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeImages.html</p> <h3>$image = $ec2-&gt;create_image(-instance_id=&gt;$id,-name=&gt;$name,%other_args)</h3>
<p>Create an image from an EBS-backed instance and return a VM::EC2::Image object. The instance must be in the &quot;stopped&quot; or &quot;running&quot; state. In the latter case, Amazon will stop the instance, create the image, and then restart it unless the -no_reboot argument is provided.</p>
<p>Arguments:</p>

<pre> -instance_id    ID of the instance to create an image from. (required)
 -name           Name for the image that will be created. (required)
 -description    Description of the new image.
 -no_reboot      If true, don't reboot the instance.
 -block_device_mapping
                 Block device mapping as a scalar or array ref. See 
                  run_instances() for the syntax.
 -block_devices  Alias of the above
</pre> <h3>$image = $ec2-&gt;register_image(-name=&gt;$name,%other_args)</h3>
<p>Register an image, creating an AMI. This can be used to create an AMI from a S3-backed instance-store bundle, or to create an AMI from a snapshot of an EBS-backed root volume.</p>
<p>Required arguments:</p>

<pre> -name                 Name for the image that will be created.
</pre>
<p>Arguments required for an EBS-backed image:</p>

<pre> -root_device_name     The root device name, e.g. /dev/sda1
 -block_device_mapping The block device mapping strings, including the
                       snapshot ID for the root volume. This can
                       be either a scalar string or an arrayref.
                       See run_instances() for a description of the
                       syntax.
 -block_devices        Alias of the above.
</pre>
<p>Arguments required for an instance-store image:</p>

<pre> -image_location      Full path to the AMI manifest in Amazon S3 storage.
</pre>
<p>Common optional arguments:</p>

<pre> -description         Description of the AMI
 -architecture        Architecture of the image (&quot;i386&quot; or &quot;x86_64&quot;)
 -kernel_id           ID of the kernel to use
 -ramdisk_id          ID of the RAM disk to use
 -virtualization_type Type of virtualization (&quot;paravirtual&quot; or &quot;hvm&quot;)
                      Default is &quot;paravirtual&quot;
 -sriov_net_support   Set to &quot;simple&quot; to enable enhanced networking for the AMI
</pre>
<p>While you do not have to specify the kernel ID, it is strongly recommended that you do so. Otherwise the kernel will have to be specified for <b>run_instances()</b>.</p>
<p>Note: Immediately after registering the image you can add tags to it and use modify_image_attribute to change launch permissions, etc.</p> <h3>$result = $ec2-&gt;deregister_image($image_id)</h3>
<p>Deletes the registered image and returns true if successful.</p> <h3>@data = $ec2-&gt;describe_image_attribute($image_id,$attribute)</h3>
<p>This method returns image attributes. Only one attribute can be retrieved at a time. The following is the list of attributes that can be retrieved:</p>

<pre> description            -- scalar
 kernel                 -- scalar
 ramdisk                -- scalar
 launchPermission       -- list of scalar
 productCodes           -- array
 blockDeviceMapping     -- list of hashref
 sriovNetSupport        -- scalar
</pre>
<p>All of these values can be retrieved more conveniently from the VM::EC2::Image object returned from <b>describe_images()</b>, so there is no attempt to parse the results of this call into Perl objects. In particular, 'blockDeviceMapping' is returned as a raw hashrefs (there also seems to be an AWS bug that causes fetching this attribute to return an AuthFailure error).</p>
<p>Please see the VM::EC2::Image <b>launchPermissions()</b> and <b>blockDeviceMapping()</b> methods for more convenient ways to get this data.</p> <h3>$boolean = $ec2-&gt;modify_image_attribute($image_id,-$attribute_name=&gt;$value)</h3>
<p>This method changes image attributes. The first argument is the image ID, and this is followed by the attribute name and the value to change it to.</p>
<p>The following is the list of attributes that can be set:</p>

<pre> -launch_add_user         -- scalar or arrayref of UserIds to grant launch permissions to
 -launch_add_group        -- scalar or arrayref of Groups to remove launch permissions from
                               (only currently valid value is &quot;all&quot;)
 -launch_remove_user      -- scalar or arrayref of UserIds to remove from launch permissions
 -launch_remove_group     -- scalar or arrayref of Groups to remove from launch permissions
 -product_code            -- scalar or array of product codes to add
 -description             -- scalar new description
</pre>
<p>You can abbreviate the launch permission arguments to -add_user, -add_group, -remove_user, -remove_group, etc.</p>
<p>Only one attribute can be changed in a single request.</p>
<p>For example:</p>

<pre>  $ec2-&gt;modify_image_attribute('ami-12345',-product_code=&gt;['abcde','ghijk']);
</pre>
<p>The result code is true if the attribute was successfully modified, false otherwise. In the latter case, $ec2-&gt;<b>error()</b> will provide the error message.</p>
<p>To make an image public, specify -launch_add_group=&gt;'all':</p>

<pre>  $ec2-&gt;modify_image_attribute('i-12345',-launch_add_group=&gt;'all');
</pre>
<p>Also see VM::EC2::Image for shortcut methods. For example:</p>

<pre> $image-&gt;add_authorized_users(1234567,999991);
</pre> <h3>$boolean = $ec2-&gt;reset_image_attribute($image_id,$attribute_name)</h3>
<p>This method resets an attribute of the given snapshot to its default value. The valid attributes are:</p>

<pre> launchPermission
</pre> <h3>$image = $ec2-&gt;copy_image(-source_region =&gt; $src, -source_image_id =&gt; $id, -name =&gt; $name, -description =&gt; $desc, -client_token =&gt; $token)</h3>
<p>Initiates the copy of an AMI from the specified source region to the region in which the API call is executed.</p>
<p>Required arguments:</p>

<pre> -source_region       -- The ID of the AWS region that contains the AMI to be
                         copied (source).
 -source_image_id     -- The ID of the Amazon EC2 AMI to copy.
</pre>
<p>Optional arguments:</p>

<pre> -name                -- The name of the new EC2 AMI in the destination region.
 -description         -- A description of the new AMI in the destination region.
 -client_token        -- Unique, case-sensitive identifier you provide to ensure
                         idempotency of the request.
</pre>
<p>Returns a VM::EC2::Image object on success;</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
