---
title: "VM::EC2::BlockDevice(3)"
name: "vm-ec2-blockdevice"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-blockdevice/"
description: "VM::EC2::BlockDevice – Object describing how to construct an EC2 block device when launching an image"
---

<p>VM::EC2::BlockDevice – Object describing how to construct an EC2 block device when launching an image</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2        = VM::EC2-&gt;new(...);
  $image      = $ec2-&gt;describe_images(-image_id=&gt;'ami-123456');
  my @devices = $image-&gt;blockDeviceMapping;
  for my $d (@devices) {
    my $virtual_device = $d-&gt;deviceName;
    my $snapshot_id    = $d-&gt;snapshotId;
    my $volume_size    = $d-&gt;volumeSize;
    my $delete         = $d-&gt;deleteOnTermination;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon block device associated with an AMI. The information in it is used to create a new volume when the AMI is launched. The object is returned by VM::EC2-&gt;<b>describe_images()</b>.</p>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> deviceName  -- name of the device, such as /dev/sda1
 virtualName -- virtual device name, such as &quot;ephemeral0&quot;
 noDevice    -- true if no device associated
 ebs         -- parameters used to automatically set up Amazon EBS
                volumes when an instance is booted. This returns
                a VM::EC2::BlockDevice::EBS object.
</pre>
<p>For your convenience, a number of the <b>ebs()</b> object's methods are passed through:</p>

<pre> snapshotId  -- ID of the snapshot used to create this EBS when an
                instance is launched from this image.
 volumeSize  -- Size of the EBS volume (in gigs).
 deleteOnTermination -- Whether this EBS will be deleted when the
                instance terminates.
 volumeType  -- The volume type, one of &quot;standard&quot; or &quot;io1&quot;
 iops        -- The number of I/O operations per second that the volume
                supports, an integer between 100 and 4000. Only valid for
                volumes of type &quot;io1&quot;.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as:</p>

<pre> deviceName=snapshotId:volumeSize:deleteOnTermination:volumeType:iops
</pre>
<p>The :iops portion is only valid when the volumeType is &quot;io1&quot;.</p>
<p>e.g.</p>

<pre> /dev/sdg=snap-12345:20:true:standard
</pre>
<p>This happens to be the same syntax used to specify block device mappings in <b>run_instances()</b>. See VM::EC2.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::BlockDevice VM::EC2::BlockDevice::Attachment VM::EC2::BlockDevice::EBS VM::EC2::Volume</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
