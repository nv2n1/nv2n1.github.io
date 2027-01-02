---
title: "VM::EC2::AvailabilityZone(3)"
name: "vm-ec2-availabilityzone"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-availabilityzone/"
description: "VM::EC2::AvailabilityZone – Object describing an Amazon availability zone"
---

<p>VM::EC2::AvailabilityZone – Object describing an Amazon availability zone</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  @zones   = $ec2-&gt;describe_availability_zones(-filter=&gt;{state=&gt;'available'});
  $zone    = $zones[0];
  $name    = $zone-&gt;zoneName;
  @messages= $zone-&gt;messages;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 availability zone, and is returned by VM::EC2-&gt;<b>describe_availability_zones()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> zoneName      -- Name of the zone, e.g. &quot;eu-west-1a&quot;
 zoneState     -- State of the availability zone, e.g. &quot;available&quot;
 regionName    -- Name of the region
 region        -- A VM::EC2::Region object corresponding to regionName
 messages      -- A list of messages about the zone
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the zoneName.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Region</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
