---
title: "VM::EC2::Image::LaunchPermission(3)"
name: "vm-ec2-image-launchpermission"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-image-launchpermission/"
description: "VM::EC2::Region – Object describing AMI launch permissions"
---

<p>VM::EC2::Region – Object describing AMI launch permissions</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  $image     = $ec2-&gt;describe_images('ami-12345');
  @users     = $image-&gt;launchPermissions;
  for (@users) {
    $group = $_-&gt;group;
    $user  = $_-&gt;userId;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon machine image launch permission, and is return by VM::EC2::Image <b>launchPermissions()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> group      -- Name of a group with launch permissions. Only
               valid value is &quot;all&quot;
 userId     -- Name of a user with launch permissions.
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the userId. If the userId is blank, then interpolates as the group.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Image</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
