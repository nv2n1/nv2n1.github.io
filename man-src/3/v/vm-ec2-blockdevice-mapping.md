---
title: "VM::EC2::BlockDevice::Mapping(3)"
name: "vm-ec2-blockdevice-mapping"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-blockdevice-mapping/"
description: "VM::EC2::BlockDevice::Mapping – Object describing an EC2 block device attached to an instance"
---

<p>VM::EC2::BlockDevice::Mapping – Object describing an EC2 block device attached to an instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2        = VM::EC2-&gt;new(...);
  $instance   = $ec2-&gt;describe_instances(-instance_id=&gt;'i-123456');
  my @devices   = $instance-&gt;blockDeviceMapping;
  for my $dev (@devices) {
    $dev       = $dev-&gt;deviceName;
    $volume_id = $dev-&gt;volumeId;
    $status    = $dev-&gt;status;
    $atime     = $dev-&gt;attachmentTime;
    $delete    = $dev-&gt;deleteOnTermination;
    $volume    = $dev-&gt;volume;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon block device associated with an instance; it is returned by Instance-&gt;<b>blockDeviceMapping()</b>.</p>
<p>Please see VM::EC2::Generic for methods shared by all VM::EC2 objects.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> deviceName  -- Name of the device, such as /dev/sda1.
 instance    -- Instance object associated with this volume.
 ebs         -- A VM::EC2::BlockDevice::Mapping::EBS object
                describing the characteristics of the attached
                EBS volume
</pre>
<p>For your convenience, a number of the <b>ebs()</b> object's methods are passed through:</p>

<pre> volumeId         -- ID of the volume.
 status           -- One of &quot;attaching&quot;, &quot;attached&quot;, &quot;detaching&quot;, &quot;detached&quot;
 attachTime       -- Time this volume was attached
 deleteOnTermination -- Whether the volume will be deleted when its attached
                   instance is deleted. Note that this will return perl true/false
                   vales, rather than the strings &quot;true&quot; &quot;false&quot;.
</pre>
<p>The <b>deleteOnTermination()</b> method can be used to retrieve or modify this flag:</p>

<pre> # get current deleteOnTermination flag
 my $current_flag = $dev-&gt;deleteOnTermination;
 # if flag is true, then set it to false
 if ($current_flag) { $dev-&gt;deleteOnTermination(0) }
</pre>
<p>In addition, the following convenience function is provided:</p> <h3>$volume = $dev-&gt;volume</h3>
<p>This returns a VM::EC2::Volume object from which more information about the volume, such as its size, can be derived.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will be interpolated as the deviceName.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::BlockDevice VM::EC2::BlockDevice::Attachment VM::EC2::BlockDevice::Mapping::EBS VM::EC2::Volume</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
