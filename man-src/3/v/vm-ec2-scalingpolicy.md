---
title: "VM::EC2::ScalingPolicy(3)"
name: "vm-ec2-scalingpolicy"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-scalingpolicy/"
description: "VM::EC2::ScalingPolicy – Object describing an AutoScaling Policy"
---

<p>VM::EC2::ScalingPolicy – Object describing an AutoScaling Policy</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2  = VM::EC2-&gt;new(...);
  @pols = $ec2-&gt;describe_policies();
  $pol  = $pols[0];
  $type = $pol-&gt;adjustment_type;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an AutoScaling Policy. It's returned by &quot;VM::EC2-&quot;<b>describe_policies()</b>&gt;.</p> <h2>METHODS</h2>
<p>These properties are supported:</p>

<pre>  adjustment_type          -- Specifies whether the ScalingAdjustment is an absolute number or a percentage of the current capacity. Valid values are ChangeInCapacity, ExactCapacity, and PercentChangeInCapacity
  alarms                   -- A list of CloudWatch Alarms related to the policy
  auto_scaling_group_name  -- The name of the Auto Scaling group associated with this scaling policy
  cooldown                 -- The amount of time, in seconds, after a scaling activity completes before any further trigger-related scaling activities can start
  min_adjustment_step      -- Changes the DesiredCapacity of the Auto Scaling group by at least the specified number of instances
  policy_arn               -- The Amazon Resource Name (ARN) of the policy
  policy_name              -- The name of the scaling policy
  scaling_adjustment       -- The number associated with the specified adjustment type. A positive value adds to the current capacity and a negative value removes from the current capacity
  name                     -- Alias for policy_name
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Jose Luis Martinez</p>
