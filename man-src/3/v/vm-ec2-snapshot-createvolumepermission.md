---
title: "VM::EC2::Snapshot::CreateVolumePermission(3)"
name: "vm-ec2-snapshot-createvolumepermission"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-snapshot-createvolumepermission/"
description: "VM::EC2::Snapshot::CreateVolumePermission – Object describing AMI create volume permissions"
---

<p>VM::EC2::Snapshot::CreateVolumePermission – Object describing AMI create volume permissions</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  $snapshot  = $ec2-&gt;describe_snapshots('snap-12345');
  @users     = $image-&gt;createVolumePermissions;
  for (@users) {
    $group = $_-&gt;group;
    $user  = $_-&gt;userId;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon volume snapshot create volume permission, and is return by VM::EC2::Snapshot <b>createVolumePermissions()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> group      -- Name of a group with launch permissions. Only
               valid value is &quot;all&quot;
 userId     -- Name of a user with launch permissions.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the userId. If the userId is blank, then interpolates as the group.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Snapshot</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
