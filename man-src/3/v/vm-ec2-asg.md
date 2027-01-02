---
title: "VM::EC2::ASG(3)"
name: "vm-ec2-asg"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-asg/"
description: "VM::EC2::ASG – Object describing an AutoScaling Group"
---

<p>VM::EC2::ASG – Object describing an AutoScaling Group</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2  = VM::EC2-&gt;new(...);
  @asgs = $ec2-&gt;describe_autoscaling_groups();
  $asg  = $asgs[0];
  $name = $asg-&gt;auto_scaling_group_name;
  @azs  = $asg-&gt;availability_zones;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an AutoScaling Group. It is returned by &quot;VM::EC2-&quot;<b>describe_autoscaling_groups()</b>&gt;.</p> <h2>METHODS</h2>
<p>These properties are supported:</p>

<pre>  auto_scaling_group_arn    -- ARN of the group
  auto_scaling_group_name   -- Name
  availability_zones        -- Zones in which this group auto scale
  created_time              -- Time of creation
  default_cooldown
  desired_capacity
  enabled_metrics
  health_check_type
  health_check_grace_period
  instance                  -- List of instances active in this group
  launch_configuration      -- Launch configuration name
  load_balancer_names       -- List of load balancers
  max_size
  min_size
  placement_group
  status
  suspended_processes
  tags
  termination_policies
  vpc_zone_identifier
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Jose Luis Martinez</p>
