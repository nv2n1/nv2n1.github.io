---
title: "VM::EC2::Volume(3)"
name: "vm-ec2-volume"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-volume/"
description: "VM::EC2::Volume – Object describing an Amazon EBS volume"
---

<p>VM::EC2::Volume – Object describing an Amazon EBS volume</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @vol = $ec2-&gt;describe_volumes;
  for my $vol (@vols) {
    $id    = $vol-&gt;volumeId;
    $size  = $vol-&gt;size;
    $snap  = $vol-&gt;snapshotId;
    $zone  = $vol-&gt;availabilityZone;
    $status = $vol-&gt;status;
    $ctime = $vol-&gt;createTime;
    @attachments = $vol-&gt;attachments;
    $attachment  = $vol-&gt;attachment;
    $origin      = $vol-&gt;from_snapshot;
    @snapshots   = $vol-&gt;to_snapshots;
  }
  $vols[0]-&gt;attach('i-12345','/dev/sdg1');
  $vols[0]-&gt;deleteOnTermination('true');
  $vols[0]-&gt;detach;
  $vols[0]-&gt;create_snapshot('automatic snapshot')</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe an Amazon EBS volume. It is returned by VM::EC2-&gt;<b>describe_volumes()</b>.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> volumeId         -- ID of this volume.
 size             -- Size of this volume (in GB).
 snapshotId       -- ID of snapshot this volume was created from.
 availabilityZone -- Availability zone in which this volume resides.
 status           -- Volume state, one of &quot;creating&quot;, &quot;available&quot;,
                     &quot;in-use&quot;, &quot;deleting&quot;, &quot;deleted&quot;, &quot;error&quot;
 createTime       -- Timestamp for when volume was created.
 volumeType       -- The volume type, one of &quot;standard&quot;, &quot;io1&quot;, or &quot;gp2&quot;
 iops             -- The number of I/O operations per second that the volume
                     supports, an integer between 100 and 4000. Only valid for
                     volumes of type &quot;io1&quot;.
 encrypted        -- True if volume is encrypted.
 tags             -- Hashref containing tags associated with this group.
                     See L&lt;VM::EC2::Generic&gt;.
</pre>
<p>In addition, this class provides several convenience functions:</p> <h3>$attachment = $vol-&gt;attachment</h3> <h3>@attachments = $vol-&gt;attachments</h3>
<p>The <b>attachment()</b> method returns a VM::EC2::BlockDevice::Attachment object describing the attachment of this volume to an instance. If the volume is unused, then this returns undef.</p>
<p>The <b>attachments()</b> method is similar, except that it returns a list of the attachments. Currently an EBS volume can only be attached to one instance at a time, but the Amazon call syntax supports multiple attachments and this method is provided for future compatibility.</p> <h3>$attachment = $vol-&gt;attach($instance,$device)</h3> <h3>$attachment = $vol-&gt;attach(-instance_id=&gt;$instance,-device=&gt;$device)</h3>
<p>Attach this volume to an instance using virtual device $device. Both arguments are required. The result is a VM::EC2::BlockDevice::Attachment object which you can monitor by calling <b>current_status()</b>:</p>

<pre>    my $a = $volume-&gt;attach('i-12345','/dev/sdg');
    while ($a-&gt;current_status ne 'attached') {
       sleep 2;
    }
    print &quot;volume is ready to go\n&quot;;
</pre> <h3>$attachment = $volume-&gt;<b>detach()</b></h3> <h3>$attachment = $volume-&gt;detach(-instance_id=&gt;$instance_id, -device=&gt;$device, -force=&gt;$force);</h3>
<p>Detaches this volume. With no arguments, will detach the volume from whatever instance it is currently attached to. Provide -instance_id and/or -device as a check that you are detaching the volume from the expected instance and device.</p>
<p>Optional arguments:</p>

<pre> -instance_id    -- ID of the instance to detach from.
 -device         -- How the device is exposed to the instance.
 -force          -- Force detachment, even if previous attempts were
                    unsuccessful.
</pre>
<p>The result is a VM::EC2::BlockDevice::Attachment object which you can monitor by calling <b>current_status()</b>:</p>

<pre>    my $a = $volume-&gt;detach;
    while ($a-&gt;current_status ne 'detached') {
       sleep 2;
    }
    print &quot;volume is ready to go\n&quot;;
</pre> <h3>$boolean = $vol-&gt;deleteOnTermination([$boolean])</h3>
<p>Get or set the deleteOnTermination flag for attached volumes. If the volume is unattached, then this causes a fatal error. Called with no arguments, this method returns the current state of the deleteOnTermination flag for the volume's attachment. Called with a true/false argument, the method sets the flag by calling <b>modify_instance_attributes()</b> on the corresponding instance and returns true if successful.</p> <h3>$snap = $vol-&gt;from_snapshot</h3>
<p>Returns the VM::EC2::Snapshot object that this volume was originally derived from. It will return undef if the resource no longer exists, or if the volume was created from scratch.</p> <h3>@snap = $vol-&gt;to_snapshots</h3>
<p>If this volume has been used to create one or more snapshots, this method will return them as a list of VM::EC2::Snapshot objects.</p> <h3>$snapshot = $vol-&gt;create_snapshot('Description')</h3>
<p>Create a snapshot of the volume and return a VM::EC2::Snapshot object. To ensure a consistent snapshot, you should unmount the volume before snapshotting it. The optional argument allows you to add a description to the snapshot.</p>
<p>Here is an example:</p>

<pre>  $s = $volume-&gt;create_snapshot(&quot;Backed up at &quot;.localtime);
  while ($s-&gt;current_status eq 'pending') {
     print &quot;Progress: &quot;,$s-&gt;progress,&quot;% done\n&quot;;
  }
  print &quot;Snapshot status: &quot;,$s-&gt;current_status,&quot;\n&quot;;
</pre> <h3>$status = $vol-&gt;current_status</h3>
<p>This returns the up-to-date status of the volume. It works by calling <b>refresh()</b> and then returning <b>status()</b>.</p> <h3>$boolean = $vol-&gt;auto_enable_io([$new_boolean])</h3>
<p>Get or set the auto-enable IO flag.</p> <h3>$boolean = $vol-&gt;<b>enable_volume_io()</b></h3>
<p>Enable volume I/O after it has been disabled by an Amazon health check. If successful, the call will return true.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the volumeId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Snapshot VM::EC2::BlockDevice VM::EC2::BlockDevice::Attachment</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
