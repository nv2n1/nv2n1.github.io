---
title: "VM::EC2::REST::ebs(3)"
name: "vm-ec2-rest-ebs"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-ebs/"
description: "VM::EC2::REST::ebs – Modules for EC2 EBS volumes"
---

<p>VM::EC2::REST::ebs – Modules for EC2 EBS volumes</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':standard';</code></pre><h2>METHODS</h2>
<p>The methods in this section allow you to query and manipulate EC2 EBS volumes and snapshots. See VM::EC2::Volume and VM::EC2::Snapshot for additional functionality provided through the object interface.</p>
<p>Implemented: <br/> AttachVolume <br/> CopySnapshot <br/> CreateSnapshot <br/> CreateVolume <br/> DeleteSnapshot <br/> DeleteVolume <br/> DescribeSnapshotAttribute <br/> DescribeSnapshots <br/> DescribeVolumes <br/> DescribeVolumeAttribute <br/> DescribeVolumeStatus <br/> DetachVolume <br/> EnableVolumeIO <br/> ModifySnapshotAttribute <br/> ModifyVolumeAttribute <br/> ResetSnapshotAttribute</p>
<p>Unimplemented: <br/> (none)</p> <h3>@v = $ec2-&gt;describe_volumes(-volume_id=&gt;\@ids,-filter=&gt;\%filters)</h3> <h3>@v = $ec2-&gt;describe_volumes(@volume_ids)</h3>
<p>Return a series of VM::EC2::Volume objects. Optional arguments:</p>

<pre> -volume_id    The id of the volume to fetch, either a string
               scalar or an arrayref.
 -filter       One or more filters to apply to the search
</pre>
<p>The -filter argument name can be omitted if there are no other arguments you wish to pass.</p>
<p>The full list of volume filters can be found at: http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVolumes.html</p> <h3>$v = $ec2-&gt;create_volume(-availability_zone=&gt;$zone,-snapshot_id=&gt;$snapshotId,-size=&gt;$size,-volume_type=&gt;$type,-iops=&gt;$iops,-encrypted=&gt;$boolean)</h3>
<p>Create a volume in the specified availability zone and return information about it.</p>
<p>Arguments:</p>

<pre> -availability_zone    -- An availability zone from
                          describe_availability_zones (required)
 -snapshot_id          -- ID of a snapshot to use to build volume from.
 -size                 -- Size of the volume, in GB (between 1 and 1024).
</pre>
<p>One or both of -snapshot_id or -size are required. For convenience, you may abbreviate -availability_zone as -zone, and -snapshot_id as -snapshot.</p>
<p>Optional Arguments:</p>

<pre> -volume_type          -- The volume type.  &quot;standard&quot;, &quot;io1&quot;, or &quot;gp2&quot;
                          Default is &quot;standard&quot;
 -iops                 -- The number of I/O operations per second (IOPS) that
                          the volume supports.  Range is 100 to 4000.  Required
                          when volume type is io1.  IOPS must be 30-to-1 ratio
                          to size.  ie: 3000 IOPS volume must be at least 100GB.
 -encrypted            -- Specifies whether the volume should be encrypted.
                          Encrypted Amazon EBS volumes may only be attached to
                          instances that support them. Volumes created from
                          encrypted snapshots are also encrypted using the same
                          key as the original volume.
                          See: http://docs.aws.amazon.com/AWSEC2/latest/UserGuide/EBSEncryption.html
</pre>
<p>The returned object is a VM::EC2::Volume object.</p> <h3>$result = $ec2-&gt;delete_volume($volume_id);</h3>
<p>Deletes the specified volume. Returns a boolean indicating success of the delete operation. Note that a volume will remain in the &quot;deleting&quot; state for some time after this call completes.</p> <h3>$attachment = $ec2-&gt;attach_volume($volume_id,$instance_id,$device);</h3> <h3>$attachment = $ec2-&gt;attach_volume(-volume_id=&gt;$volume_id,-instance_id=&gt;$instance_id,-device=&gt;$device);</h3>
<p>Attaches the specified volume to the instance using the indicated device. All arguments are required:</p>

<pre> -volume_id      -- ID of the volume to attach. The volume must be in
                    &quot;available&quot; state.
 -instance_id    -- ID of the instance to attach to. Both instance and
                    attachment must be in the same availability zone.
 -device         -- How the device is exposed to the instance, e.g.
                    '/dev/sdg'.
</pre>
<p>The result is a VM::EC2::BlockDevice::Attachment object which you can monitor by calling <b>current_status()</b>:</p>

<pre>    my $a = $ec2-&gt;attach_volume('vol-12345','i-12345','/dev/sdg');
    while ($a-&gt;current_status ne 'attached') {
       sleep 2;
    }
    print &quot;volume is ready to go\n&quot;;
</pre>
<p>or more simply</p>

<pre>    my $a = $ec2-&gt;attach_volume('vol-12345','i-12345','/dev/sdg');
    $ec2-&gt;wait_for_attachments($a);
</pre> <h3>$attachment = $ec2-&gt;detach_volume($volume_id)</h3> <h3>$attachment = $ec2-&gt;detach_volume(-volume_id=&gt;$volume_id,-instance_id=&gt;$instance_id, -device=&gt;$device, -force=&gt;$force);</h3>
<p>Detaches the specified volume from an instance.</p>

<pre> -volume_id      -- ID of the volume to detach. (required)
 -instance_id    -- ID of the instance to detach from. (optional)
 -device         -- How the device is exposed to the instance. (optional)
 -force          -- Force detachment, even if previous attempts were
                    unsuccessful. (optional)
</pre>
<p>The result is a VM::EC2::BlockDevice::Attachment object which you can monitor by calling <b>current_status()</b>:</p>

<pre>    my $a = $ec2-&gt;detach_volume('vol-12345');
    while ($a-&gt;current_status ne 'detached') {
       sleep 2;
    }
    print &quot;volume is ready to go\n&quot;;
</pre>
<p>Or more simply:</p>

<pre>    my $a = $ec2-&gt;detach_volume('vol-12345');
    $ec2-&gt;wait_for_attachments($a);
    print &quot;volume is ready to go\n&quot; if $a-&gt;current_status eq 'detached';
</pre> <h3>$ec2-&gt;wait_for_attachments(@attachment)</h3>
<p>Wait for all members of the provided list of VM::EC2::BlockDevice::Attachment objects to reach some terminal state (&quot;attached&quot; or &quot;detached&quot;), and then return a hash reference that maps each attachment to its final state.</p>
<p>Typical usage:</p>

<pre>    my $i = 0;
    my $instance = 'i-12345';
    my @attach;
    foreach (@volume) {
        push @attach,$_-&gt;attach($instance,'/dev/sdf'.$i++;
    }
    my $s = $ec2-&gt;wait_for_attachments(@attach);
    my @failed = grep($s-&gt;{$_} ne 'attached'} @attach;
    warn &quot;did not attach: &quot;,join ', ',@failed;
</pre>
<p>If no terminal state is reached within a set timeout, then this method returns undef and sets $ec2-&gt;<b>error_str()</b> to a suitable message. The timeout, which defaults to 10 minutes (600 seconds), can be get or set with $ec2-&gt;<b>wait_for_timeout()</b>.</p> <h3>@v = $ec2-&gt;describe_volume_status(@volume_ids)</h3> <h3>@v = $ec2-&gt;describe_volume_status(\%filters)</h3> <h3>@v = $ec2-&gt;describe_volume_status(-volume_id=&gt;\@ids,-filter=&gt;\%filters)</h3>
<p>Return a series of VM::EC2::Volume::StatusItem objects. Optional arguments:</p>

<pre> -volume_id    The id of the volume to fetch, either a string
               scalar or an arrayref.
 -filter       One or more filters to apply to the search
 -max_results  Maximum number of items to return (must be more than
                5).
</pre>
<p>The -filter argument name can be omitted if there are no other arguments you wish to pass.</p>
<p>The full list of volume filters can be found at: http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVolumeStatus.html</p>
<p>If -max_results is specified, then the call will return at most the number of volume status items you requested. You may see whether there are additional results by calling <b>more_volume_status()</b>, and then retrieve the next set of results with additional call(s) to <b>describe_volume_status()</b>:</p>

<pre> my @results = $ec2-&gt;describe_volume_status(-max_results =&gt; 10);
 do_something(\@results);
 while ($ec2-&gt;more_volume_status) {
    @results = $ec2-&gt;describe_volume_status;
    do_something(\@results);
 }
</pre> <h3>$ec2-&gt;wait_for_volumes(@volumes)</h3>
<p>Wait for all members of the provided list of volumes to reach some terminal state (&quot;available&quot;, &quot;in-use&quot;, &quot;deleted&quot; or &quot;error&quot;), and then return a hash reference that maps each volume ID to its final state.</p>
<p>If no terminal state is reached within a set timeout, then this method returns undef and sets $ec2-&gt;<b>error_str()</b> to a suitable message. The timeout, which defaults to 10 minutes (600 seconds), can be get or set with $ec2-&gt;<b>wait_for_timeout()</b>.</p> <h3>@data = $ec2-&gt;describe_volume_attribute($volume_id,$attribute)</h3>
<p>This method returns volume attributes. Only one attribute can be retrieved at a time. The following is the list of attributes that can be retrieved:</p>

<pre> autoEnableIO                      -- boolean
 productCodes                      -- list of scalar
</pre>
<p>These values can be retrieved more conveniently from the VM::EC2::Volume object returned from <b>describe_volumes()</b>:</p>

<pre> $volume-&gt;auto_enable_io(1);
 @codes = $volume-&gt;product_codes;
</pre> <h3>$boolean = $ec2-&gt;enable_volume_io($volume_id)</h3> <h3>$boolean = $ec2-&gt;enable_volume_io(-volume_id=&gt;$volume_id)</h3>
<p>Given the ID of a volume whose I/O has been disabled (e.g. due to hardware degradation), this method will re-enable the I/O and return true if successful.</p> <h3>@snaps = $ec2-&gt;describe_snapshots(@snapshot_ids)</h3> <h3>@snaps = $ec2-&gt;describe_snapshots(-snapshot_id=&gt;\@ids,%other_args)</h3>
<p>Returns a series of VM::EC2::Snapshot objects. All arguments are optional:</p>

<pre> -snapshot_id     ID of the snapshot
 -owner           Filter by owner ID
 -restorable_by   Filter by IDs of a user who is allowed to restore
                   the snapshot
 -filter          Tags and other filters
</pre>
<p>The -filter argument name can be omitted if there are no other arguments you wish to pass.</p>
<p>The full list of applicable filters can be found at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeSnapshots.html</p> <h3>@data = $ec2-&gt;describe_snapshot_attribute($snapshot_id,$attribute)</h3>
<p>This method returns snapshot attributes. The first argument is the snapshot ID, and the second is the name of the attribute to fetch. Currently Amazon defines two attributes:</p>

<pre> createVolumePermission   -- return a list of user Ids who are
                             allowed to create volumes from this snapshot.
 productCodes             -- product codes for this snapshot
</pre>
<p>The result is a raw hash of attribute values. Please see VM::EC2::Snapshot for a more convenient way of accessing and modifying snapshot attributes.</p> <h3>$boolean = $ec2-&gt;modify_snapshot_attribute($snapshot_id,-$argument=&gt;$value)</h3>
<p>This method changes snapshot attributes. The first argument is the snapshot ID, and this is followed by an attribute modification command and the value to change it to.</p>
<p>Currently the only attribute that can be changed is the createVolumeAttribute. This is done through the following arguments</p>

<pre> -createvol_add_user         -- scalar or arrayref of UserIds to grant create volume permissions to
 -createvol_add_group        -- scalar or arrayref of Groups to remove create volume permissions from
                               (only currently valid value is &quot;all&quot;)
 -createvol_remove_user      -- scalar or arrayref of UserIds to remove from create volume permissions
 -createvol_remove_group     -- scalar or arrayref of Groups to remove from create volume permissions
</pre>
<p>You can abbreviate these to -add_user, -add_group, -remove_user, -remove_group, etc.</p>
<p>See VM::EC2::Snapshot for more convenient methods for interrogating and modifying the create volume permissions.</p> <h3>$boolean = $ec2-&gt;reset_snapshot_attribute($snapshot_id,$attribute)</h3>
<p>This method resets an attribute of the given snapshot to its default value. The only valid attribute at this time is &quot;createVolumePermission.&quot;</p> <h3>$snapshot = $ec2-&gt;create_snapshot($volume_id)</h3> <h3>$snapshot = $ec2-&gt;create_snapshot(-volume_id=&gt;$vol,-description=&gt;$desc)</h3>
<p>Snapshot the EBS volume and store it to S3 storage. To ensure a consistent snapshot, the volume should be unmounted prior to initiating this operation.</p>
<p>Arguments:</p>

<pre> -volume_id    -- ID of the volume to snapshot (required)
 -description  -- A description to add to the snapshot (optional)
</pre>
<p>The return value is a VM::EC2::Snapshot object that can be queried through its <b>current_status()</b> interface to follow the progress of the snapshot operation.</p>
<p>Another way to accomplish the same thing is through the VM::EC2::Volume interface:</p>

<pre>  my $volume = $ec2-&gt;describe_volumes(-filter=&gt;{'tag:Name'=&gt;'AccountingData'});
  $s = $volume-&gt;create_snapshot(&quot;Backed up at &quot;.localtime);
  while ($s-&gt;current_status eq 'pending') {
     print &quot;Progress: &quot;,$s-&gt;progress,&quot;% done\n&quot;;
  }
  print &quot;Snapshot status: &quot;,$s-&gt;current_status,&quot;\n&quot;;
</pre> <h3>$boolean = $ec2-&gt;delete_snapshot($snapshot_id)</h3>
<p>Delete the indicated snapshot and return true if the request was successful.</p> <h3>$snapshot = $ec2-&gt;copy_snapshot(-source_region=&gt;$region,-source_snapshot_id=&gt;$id,-description=&gt;$desc)</h3> <h3>$snapshot = $ec2-&gt;copy_snapshot(-region=&gt;$region,-snapshot_id=&gt;$id,-description=&gt;$desc)</h3>
<p>Copies an existing snapshot within the same region or from one region to another.</p>
<p>Required arguments:</p>

<pre> -source_region       -- The region the existing snapshot to copy resides in
 -source_snapshot_id  -- The snapshot ID of the snapshot to copy
 -region              -- Alias for -source_region
 -snapshot_id         -- Alias for -source_snapshot_id
</pre>
<p>Currently, the DestinationRegion and PresignedUrl API arguments are not supported. Therefore, copying encrypted snapshots between regions is not yet possible.</p>
<p>Optional arguments:</p>

<pre> -description         -- A description of the new snapshot
</pre>
<p>The return value is a VM::EC2::Snapshot object that can be queried through its <b>current_status()</b> interface to follow the progress of the snapshot operation.</p> <h3>$ec2-&gt;wait_for_snapshots(@snapshots)</h3>
<p>Wait for all members of the provided list of snapshots to reach some terminal state (&quot;completed&quot;, &quot;error&quot;), and then return a hash reference that maps each snapshot ID to its final state.</p>
<p>This method may potentially wait forever. It has no set timeout. Wrap it in an eval{} and set <b>alarm()</b> if you wish to timeout.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
