---
title: "VM::EC2::LaunchConfiguration(3)"
name: "vm-ec2-launchconfiguration"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-launchconfiguration/"
description: "VM::EC2::LaunchConfiguration – Object describing a Launch Configuration"
---

<p>VM::EC2::LaunchConfiguration – Object describing a Launch Configuration</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2  = VM::EC2-&gt;new(...);
  @lcs  = $ec2-&gt;describe_launch_configurations();</code></pre><h2>DESCRIPTION</h2>
<p>This object represents a launch configuration. It is returned by &quot;VM::EC2-&quot;<b>describe_launch_configurations()</b>&gt;.</p> <h2>METHODS</h2>
<p>These properties are supported:</p>

<pre>  block_device_mappings
  created_time
  ebs_optimized
  iam_instance_profile
  image_id
  instance_monitoring
  instance_type
  kernel_id
  key_name
  launch_configuration_arn
  launch_configuration_name
  ramdisk_id
  security_groups
  spot_price
  user_data
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Jose Luis Martinez</p>
