---
title: "VM::EC2::REST::autoscaling(3)"
name: "vm-ec2-rest-autoscaling"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-autoscaling/"
description: "VM::EC2::REST::autoscaling"
---

<h2>NAME VM::EC2::REST::autoscaling - Autoscaling groups and launch configurations</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':autoscaling';</code></pre><h2>METHODS</h2>
<p>This module provides VM::EC2 methods for autoscaling groups and launch configurations. Not all of the Amazon API is implemented, but the most common functions are available.</p>
<p>Implemented: <br/> CreateAutoScalingGroup <br/> CreateLaunchConfiguration <br/> DeleteAutoScalingGroup <br/> DeleteLaunchConfiguration <br/> DeletePolicy <br/> DescribeAutoScalingGroups <br/> DescribeLaunchConfigurations <br/> DescribePolicies <br/> ExecutePolicy <br/> PutScalingPolicy <br/> ResumeProcesses <br/> SuspendProcesses <br/> UpdateAutoScalingGroup</p>
<p>Unimplemented: <br/> CreateOrUpdateTags <br/> DeleteNotificationConfiguration <br/> DeleteScheduledAction <br/> DeleteTags <br/> DescribeAdjustmentTypes <br/> DescribeAutoScalingInstances <br/> DescribeAutoScalingNotificationTypes <br/> DescribeMetricCollectionTypes <br/> DescribeNotificationConfigurations <br/> DescribeScalingActivities <br/> DescribeScalingProcessTypes <br/> DescribeScheduledActions <br/> DescribeTags <br/> DescribeTerminationPolicyTypes <br/> DisableMetricsCollection <br/> EnableMetricsCollection <br/> PutNotificationConfiguration <br/> PutScheduledUpdateGroupAction <br/> SetDesiredCapacity <br/> SetInstanceHealth <br/> TerminateInstanceInAutoScalingGroup</p> <h3>@lc = $ec2-&gt;describe_launch_configurations(-names =&gt; \@names);</h3> <h3>@lc = $ec-&gt;describe_launch_configurations(@names);</h3>
<p>Provides detailed information for the specified launch configuration(s).</p>
<p>Optional parameters are:</p>

<pre>  -launch_configuration_names   Name of the Launch config.
                                  This can be a string scalar or an arrayref.
  -name  Alias for -launch_configuration_names
</pre>
<p>Returns a series of VM::EC2::LaunchConfiguration objects.</p> <h3>$success = $ec2-&gt;create_launch_configuration(%args);</h3>
<p>Creates a new launch configuration.</p>
<p>Required arguments:</p>

<pre>  -name           -- scalar, name for the Launch config.
  -image_id       -- scalar, AMI id which this launch config will use
  -instance_type  -- scalar, instance type of the Amazon EC2 instance.
</pre>
<p>Optional arguments:</p>

<pre>  -block_device_mappings  -- list of hashref
  -ebs_optimized          -- scalar (boolean). false by default
  -iam_instance_profile   -- scalar
  -instance_monitoring    -- scalar (boolean). true by default
  -kernel_id              -- scalar
  -key_name               -- scalar
  -ramdisk                -- scalar
  -security_groups        -- list of scalars
  -spot_price             -- scalar
  -user_data              -- scalar
</pre>
<p>Returns true on successful execution.</p> <h3>$success = $ec2-&gt;delete_launch_configuration(-name =&gt; $name);</h3>
<p>Deletes a launch config.</p>

<pre>  -name     Required. Name of the launch config to delete
</pre>
<p>Returns true on success.</p> <h3>@asg = $ec2-&gt;describe_autoscaling_groups(-auto_scaling_group_names =&gt; \@names);</h3>
<p>Returns information about autoscaling groups</p>

<pre>  -auto_scaling_group_names     List of auto scaling groups to describe
  -names                        Alias of -auto_scaling_group_names
</pre>
<p>Returns a list of VM::EC2::ASG.</p> <h3>$success = $ec2-&gt;create_autoscaling_group(-name =&gt; $name, -launch_config =&gt; $lc, -max_size =&gt; $max_size, -min_size =&gt; $min_size);</h3>
<p>Creates a new autoscaling group.</p>
<p>Required arguments:</p>

<pre>  -name             Name for the autoscaling group
  -launch_config    Name of the launch configuration to be used
  -max_size         Max number of instances to be run at once
  -min_size         Min number of instances
</pre>
<p>Optional arguments:</p>

<pre>  -availability_zones   List of availability zone names
  -load_balancer_names  List of ELB names
  -tags                 List of tags to apply to the instances run
  -termination_policies List of policy names
  -default_cooldown     Time in seconds between autoscaling activities
  -desired_capacity     Number of instances to be run after creation
  -health_check_type    One of &quot;ELB&quot; or &quot;EC2&quot;
  -health_check_grace_period    Mandatory for health check type ELB. Number of
                                seconds between an instance is started and the
                                autoscaling group starts checking its health
  -placement_group      Physical location of your cluster placement group
  -vpc_zone_identifier  Strinc containing a comma-separated list of subnet 
                        identifiers
</pre>
<p>Returns true on success.</p> <h3>$success = $ec2-&gt;delete_autoscaling_group(-name =&gt; $name)</h3>
<p>Deletes an autoscaling group.</p>

<pre>  -name     Name of the autoscaling group to delete
</pre>
<p>Returns true on success.</p> <h3>$success = $ec2-&gt;update_autoscaling_group(-name =&gt; $name);</h3>
<p>Updates an autoscaling group. Only required parameter is &quot;-name&quot;</p>
<p>Optional arguments:</p>

<pre>  -availability_zones       List of AZ's
  -termination_policies     List of policy names
  -default_cooldown
  -desired_capacity
  -health_check_type
  -health_check_grace_period
  -launch_configuration_name
  -placement_group
  -vpc_zone_identifier
  -max_size
  -min_size
</pre>
<p>Returns true on success;</p> <h3>$success = $ec2-&gt;suspend_processes(-name =&gt; $asg_name, -scaling_processes =&gt; \@procs);</h3>
<p>Suspend the requested autoscaling processes.</p>

<pre>  -name                 Name of the autoscaling group
  -scaling_processes    List of process names to suspend. Valid processes are:
        Launch
        Terminate
        HealthCheck
        ReplaceUnhealty
        AZRebalance
        AlarmNotification
        ScheduledActions
        AddToLoadBalancer
</pre>
<p>Returns true on success.</p> <h3>$success = $ec2-&gt;resume_processes(-name =&gt; $asg_name, -scaling_processes =&gt; \@procs);</h3>
<p>Resumes the requested autoscaling processes. It accepts the same arguments than &quot;suspend_processes&quot;.</p>
<p>Returns true on success.</p> <h3>@arguments = $ec2-&gt;autoscaling_tags($argname, \%args)</h3> <h3>@asg = $ec2-&gt;describe_policies(-auto_scaling_group_name =&gt; $name);</h3>
<p>Returns information about autoscaling policies</p>

<pre>  -auto_scaling_group_name      The name of the Auto Scaling group
  -policy_names                 An array of policy names or policy ARNs to be described. If this list is omitted, all policy names are described. If an auto scaling group name is provided, the results are limited to that group. The list of requested policy names cannot contain more than 50 items. If unknown policy names are requested, they are ignored with no error.
  -names                        Alias of -auto_scaling_group_names
</pre>
<p>Returns a list of VM::EC2::ScalingPolicy.</p> <h3>$success = $ec2-&gt;put_scaling_policy</h3>
<p>Creates or updates a policy for an Auto Scaling group.</p>
<p>Required arguments:</p>

<pre>  -policy_name             The name of the policy to update or create.
  -name                    Alias for -policy_name
  -auto_scaling_group_name The name or ARN of the Auto Scaling group.
  -scaling_adjustment      Number of instances by which to scale. 
  -adjustment_type         Specifies whether -scaling_adjustment is an absolute
                           number or a percentage of the current capacity.
                           Valid values are:
        ChangeInCapacity
        ExactCapacity
        PercentChangeInCapacity
</pre>
<p>Optional arguments:</p>

<pre>  -cooldown             The amount of time, in seconds, after a scaling
                        activity completes and before the next scaling acitvity
                        can start. 
  -min_adjustment_step  Used with PercentChangeInCapacity as -adjustment_type.
</pre>
<p>Returns true on success</p> <h3>$success = $ec2-&gt;delete_policy(-policy_name =&gt; $name)</h3>
<p>Deletes a policy</p>
<p>Required arguments:</p>

<pre>  -policy_name                  Name or ARN of the policy
  -name                         Alias for -policy_name
  -auto_scaling_group_name      Name of the Auto Scaling Group, required when
                                specifying policy by name (not by ARN)
</pre>
<p>Returns true on success</p> <h3>$success = $ec2-&gt;execute_policy(-policy_name =&gt; $name)</h3>
<p>Runs a policy</p>
<p>Required arguments:</p>

<pre>  -policy_name                  Name or ARN of the policy
  -name                         Alias for -policy_name
  -auto_scaling_group_name      Name of the Auto Scaling Group, required when
                                specifying policy by name (not by ARN)
</pre>
<p>Optional arguments:</p>

<pre>  -honor_cooldown               Set to true if you want AutoScaling to reject
                                the request when it is in cooldown
</pre>
<p>Returns true on success</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
