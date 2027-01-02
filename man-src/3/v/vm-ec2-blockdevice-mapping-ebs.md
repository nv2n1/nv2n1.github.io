---
title: "VM::EC2::BlockDevice::Mapping::EBS(3)"
name: "vm-ec2-blockdevice-mapping-ebs"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-blockdevice-mapping-ebs/"
description: "VM::EC2::BlockDevice::Mapping::EBS – Object describing an EBS volume that has been mapped onto an Amazon EC2 instance"
---

<p>VM::EC2::BlockDevice::Mapping::EBS – Object describing an EBS volume that has been mapped onto an Amazon EC2 instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  my $instance  = $ec2-&gt;describe_instances(-instance_id=&gt;'i-123456');
  my @devices   = $instance-&gt;blockDeviceMapping;
  for my $d (@devices) {
    my $ebs = $d-&gt;ebs;
    $volume_id = $ebs-&gt;volumeId;
    $status    = $ebs-&gt;status;
    $atime     = $ebs-&gt;attachmentTime;
    $delete    = $ebs-&gt;delete;
    $volume    = $ebs-&gt;volume;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe an Amazon EBS volume that is mapped onto an EC2 block device. It is returned by VM::EC2-&gt;<b>describe_instances()</b>.</p>
<p>It is easy to confuse this with VM::EC2::BlockDevice::EBS, which describes the parameters needed to create the EBS volume when an image is launched. This class is instead used to describe an active mapping between an instance's block device and the underlying EBS volume.</p>
<p>Because all the methods in this class are passed through to VM::EC2::BlockDeviceMapping, it is somewhat simpler to call them directly on the BlockDeviceMapping object:</p>

<pre>  my $instance  = $ec2-&gt;describe_instances(-instance_id=&gt;'i-123456');
  my @devices   = $instance-&gt;blockDeviceMapping;
  for my $d (@devices) {
    $volume_id = $d-&gt;volumeId;
    $status    = $d-&gt;status;
    $atime     = $d-&gt;attachmentTime;
    $delete    = $d-&gt;delete;
    $volume    = $d-&gt;volume;
  }
</pre> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> volumeId         -- ID of the volume.
 status           -- One of &quot;attaching&quot;, &quot;attached&quot;, &quot;detaching&quot;, &quot;detached&quot;
 attachTime       -- Time this volume was attached
 deleteOnTermination -- Whether the volume will be deleted when its attached
                      instance is deleted. Note that this returns the perl
                      0/1 booleans rather than &quot;false&quot;/&quot;true&quot; strings.
</pre>
<p>In addition, the following convenience method is supported:</p> <h3>$vol = $ebs-&gt;volume</h3>
<p>This returns the VM::EC2::Volume object that corresponds to this EBS. The volume will provide additional information, such as availabilit zone.</p> <h2>STRING OVERLOADING</h2>
<p>NONE</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Snapshot VM::EC2::BlockDevice VM::EC2::BlockDevice::Attachment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
