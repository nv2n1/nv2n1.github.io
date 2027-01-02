---
title: "VM::EC2::BlockDevice::EBS(3)"
name: "vm-ec2-blockdevice-ebs"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-blockdevice-ebs/"
description: "VM::EC2::BlockDevice::EBS – Object describing how to initialize an Amazon EBS volume from an image"
---

<p>VM::EC2::BlockDevice::EBS – Object describing how to initialize an Amazon EBS volume from an image</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $image      = $ec2-&gt;describe_images(-image_id=&gt;'ami-123456');
  my @devices = $image-&gt;blockDeviceMapping;
  for my $d (@devices) {
    my $ebs = $d-&gt;ebs;
    my $snapshot_id    = $ebs-&gt;snapshotId;
    my $size           = $ebs-&gt;volumeSize;
    my $delete         = $ebs-&gt;deleteOnTermination;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the parameters used to create an Amazon EBS volume when running an image. Generally you will not call this directly, as all its methods are passed through by the VM::EC2::BlockDevice object returned from the <b>blockDeviceMapping()</b> call.</p>
<p>See VM::EC2::BlockDevice for a simpler way to get the information needed.</p>
<p>It is easy to confuse this with VM::EC2::BlockDevice::Mapping::EBS, which describes the attachment of an existing EBS volume to an instance. This class is instead used to store the parameters that will be used to generate a new EBS volume when an image is launched.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> snapshotId  -- ID of the snapshot used to create this EBS when an
                instance is launched from this image.
 volumeSize  -- Size of the EBS volume (in gigs).
 deleteOnTermination -- Whether this EBS will be deleted when the
                instance terminates. Note that this will return
                perl 0/1 values rather than the strings &quot;false&quot;/&quot;true&quot;
 volumeType  -- The volume type, one of &quot;standard&quot; or &quot;io1&quot;
 iops        -- The number of I/O operations per second that the volume
                supports, an integer between 100 and 2000. Only valid for
                volumes of type &quot;io1&quot;.
</pre> <h2>STRING OVERLOADING</h2>
<p>NONE.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Snapshot VM::EC2::BlockDevice</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
