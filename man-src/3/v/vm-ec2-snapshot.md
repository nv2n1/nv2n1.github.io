---
title: "VM::EC2::Snapshot(3)"
name: "vm-ec2-snapshot"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-snapshot/"
description: "VM::EC2::Snapshot – Object describing an Amazon EBS snapshot"
---

<p>VM::EC2::Snapshot – Object describing an Amazon EBS snapshot</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @snap = $ec2-&gt;describe_snapshots;
  for my $snap (@snapshots) {
      $id    = $snap-&gt;snapshotId;
      $vol   = $snap-&gt;volumeId;
      $state = $snap-&gt;status;
      $time  = $snap-&gt;startTime;
      $progress = $snap-&gt;progress;
      $size  = $snap-&gt;volumeSize;
      $description = $snap-&gt;description;
      $tags  = $snap-&gt;tags;
  }
 # use a snapshot as the root device for a new AMI
 $ami = $snap-&gt;register_image(-name         =&gt; 'My new image',
                               -kernel_id    =&gt; 'aki-407d9529',
                               -architecture =&gt; 'i386');
 #create a volume from the snapshot
 $vol = $snap-&gt;create_volume(-zone =&gt; 'us-east-1a');</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe an Amazon EBS snapshot.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> snapshotId       -- ID of this snapshot
 ownerId          -- Owner of this snapshot
 volumeId         -- ID of the volume snapshot was taken from
 status           -- Snapshot state, one of &quot;pending&quot;, &quot;completed&quot; or &quot;error&quot;
 startTime        -- Timestamp for when snapshot was begun.
 progress         -- The progress of the snapshot, in percent.
 volumeSize       -- Size of the volume, in gigabytes.
 description      -- Description of the snapshot
 ownerAlias       -- AWS account alias, such as &quot;self&quot;.
 encrypted        -- True if snapshot is encrypted
 tags             -- Hashref containing tags associated with this group.
                     See L&lt;VM::EC2::Generic&gt;.
</pre>
<p>In addition, this class provides several convenience functions:</p> <h3>$vol = $snap-&gt;from_volume</h3>
<p>Returns the VM::EC2::Volume object that this snapshot was originally derived from. If the original volume no longer exists because it has been deleted, this will return undef; if -raise_error was passed to the VM::EC2 object, this will raise an exception.</p> <h3>@vol = $snap-&gt;to_volumes</h3>
<p>Returns all VM::EC2::Volume objects that were derived from this snapshot. If no volumes currently exist that satisfy this criteria, returns an empty list, but will not raise an error.</p> <h3>$image = $snap-&gt;register_image(%args)</h3>
<p>Register a new AMI using this snapshot as the root device. By default, the root device will be mapped to /dev/sda1 and will delete on instance termination. You can modify this behavior and add additional block devices.</p>
<p>Arguments:</p>

<pre> -name                 Name for this image (required)
 -description          Description of this image
 -kernel_id            Kernel for this image (recommended)
 -ramdisk_id           Ramdisk for this image
 -architecture         Architecture (&quot;i386&quot; or &quot;x86_64&quot;)
 -root_device_name     Specify the root device based
                       on this snapshot (/dev/sda1).
 -root_size            Size of the root volume (defaults
                       to size of the snapshot).
 -root_delete_on_termination   True value (default) to delete
                       the root volume after the instance
                       terminates. False value to keep the
                       EBS volume available.
 -block_device_mapping Additional block devices you wish to
                       incorporate into the image.
 -block_devices        Same as above.
</pre>
<p>See VM::EC2 for information on the syntax of the -block_device_mapping argument. If the root device is explicitly included in the block device mapping argument, then the arguments specified in -root_size, and -root_delete_on_termination will be ignored, and the current snapshot will not automatically be used as the root device.</p>
<p>The return value is a VM::EC2::Image. You can call its <b>current_status()</b> method to poll its availability:</p>

<pre>  $snap = $ec2-&gt;describe_snapshots('snap-123456');
  $ami = $snap-&gt;register_image(-name          =&gt; 'My new image',
                               -kernel_id     =&gt; 'aki-407d9529',
                               -architecture  =&gt; 'i386',
                               -block_devices =&gt; '/dev/sdc=ephemeral0'
  ) or die $ec2-&gt;error_str;
  while ($ami-&gt;current_status eq 'pending') {
    print &quot;$ami: &quot;,$ami-&gt;current_status,&quot;\n&quot;
    sleep 30;  # takes a long time to register some images
  }
  print &quot;$ami is ready to go\n&quot;;
</pre> <h3>$volume = $snap-&gt;create_volume(%args)</h3>
<p>Create a new volume from this snapshot. Arguments are:</p>

<pre> -availability_zone    -- An availability zone from
                          describe_availability_zones (required)
 -size                 -- Size of the volume, in GB (between 1 and 1024).
</pre>
<p>If -size is not provided, then the new volume will have the same size as the snapshot.</p>
<p>Optional Arguments:</p>

<pre> -volume_type          -- The volume type.  standard or io1, default is
                          standard
 -iops                 -- The number of I/O operations per second (IOPS) that
                          the volume supports.  Range is 100 to 4000.  Required
                          when volume type is io1.  IOPS must be 30-to-1 ratio
                          to size.  ie: 3000 IOPS volume must be at least 100GB.
</pre>
<p>On success, the returned value is a VM::EC2::Volume object.</p> <h3>$status = $snap-&gt;current_status</h3>
<p>Refreshes the snapshot and returns its current status.</p> <h3>$boolean = $snapshot-&gt;is_public</h3>
<p>Return true if the snapshot's createVolume permissions allow the &quot;all&quot; group to create volumes from the snapshot.</p> <h3>$boolean = $snapshot-&gt;make_public($public)</h3>
<p>Modify the createVolumePermission attribute to allow the &quot;all&quot; group to create volumes from this snapshot. Provide a true value to make the snapshot public, a false one to make it private.</p> <h3>@user_ids = $snap-&gt;<b>createVolumePermissions()</b></h3> <h3>@user_ids = $snap-&gt;authorized_users</h3>
<p>Returns a list of user IDs with createVolume permissions for this snapshot. The result is a list of VM::EC2::Snapshot::CreateVolumePermission objects, which interpolate as strings corresponding to either the user ID, or the group named &quot;all.&quot;</p>
<p>The two methods are aliases of each other.</p> <h3>$boolean = $snap-&gt;add_authorized_users($id1,$id2,...)</h3> <h3>$boolean = $snap-&gt;remove_authorized_users($id1,$id2,...)</h3> <h3>$boolean = $snap-&gt;reset_authorized_users</h3>
<p>These methods add and remove user accounts which have createVolume permissions for the snapshot. The result code indicates whether the list of user IDs were successfully added or removed. To add the &quot;all&quot; group, use <b>make_public()</b>.</p>
<p><b>reset_authorized_users()</b> resets the list users authored to create volumes from this snapshot to empty, effectively granting volume creation to the owner only.</p>
<p>See also <b>authorized_users()</b>.</p> <h3>$size = $snap-&gt;size</h3>
<p>Alias to volumeSize, provided for consistency with VM::EC2::Volume-&gt;size.</p> <h3>$snap-&gt;refresh</h3>
<p>Refreshes the snapshot from information provided by AWS. Use before checking progress or other changeable elements.</p> <h3>$snapshot_copy = $snapshot-&gt;copy(-region=&gt;$dest_region, -description=&gt;$desc)</h3>
<p>Copies the snapshot to the same or different region.</p>
<p>Required Argument: <br/> -region The region to copy the snapshot to</p>
<p>Optional Argument: <br/> -description Description of the new snapshot</p>
<p>Returns a VM::EC2::Snapshot object if successful.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the snapshotId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::Volume</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
