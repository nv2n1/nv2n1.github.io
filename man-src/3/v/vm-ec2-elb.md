---
title: "VM::EC2::ELB(3)"
name: "vm-ec2-elb"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elb/"
description: "VM::EC2::ELB – Object describing an Elastic Load Balancer"
---

<p>VM::EC2::ELB -- Object describing an Elastic Load Balancer</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  $lb = $ec2-&gt;create_load_balancer(%args);
    or
  $lb = $ec2-&gt;describe_load_balancers(-load_balancer_name=&gt;'my-lb');
  @zones        = $lb-&gt;AvailabilityZones;
  $created      = $lb-&gt;CreatedTime;
  $dns_name     = $lb-&gt;DNSName;
  $health_check = $lb-&gt;HealthCheck;
  @instances    = $lb-&gt;Instances;
  @list_desc    = $lb-&gt;ListenerDescriptions;
  $name         = $lb-&gt;LoadBalancerName;
  @policies_obj = $lb-&gt;Policies;
  @policies     = $lb-&gt;describe_policies(-policy_names=&gt;'mypolicy'); 
  $scheme       = $lb-&gt;Scheme;
  $sg_name      = $lb-&gt;SourceSecurityGroup;
  $success      = $lb-&gt;create_load_balancer_listeners(%args);
  $success      = $lb-&gt;enable_availability_zones_for_load_balancer(@zones);
  @list         = $lb-&gt;register_instances_with_load_balancer(-instances =&gt; 'i-12345678');
  $state        = $lb-&gt;describe_instance_health(-instances =&gt; 'i-12345678')
  $success      = $lb-&gt;delete_load_balancer;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon Elastic Load Balancer and is returned by VM::EC2-&gt;<b>describe_load_balancers()</b> and VM::EC2-&gt;<b>create_load_balancer()</b>. In addition to methods to query the ELB's attributes, there are methods that manage the ELB's lifecycle and properties.</p> <h2>METHODS</h2>
<p>The following object methods are supported:</p>

<pre> AvailabilityZones         -- The enabled availability zones for the ELB in the
                              form of an array of L&lt;VM::EC2::AvailabilityZone&gt;
                              objects.
 BackendServerDescriptions -- The backend server descriptions.
 CreatedTime               -- The creation date of the ELB.
 DNSName                   -- The DNS name of the ELB.
 HealthCheck               -- The health check associated with the ELB in the
                              form of a L&lt;VM::EC2::ELB::HealthCheck&gt; object.
 Instances                 -- The instances that the ELB points to, in the form
                              of an array of L&lt;VM::EC2::Instance&gt; objects.
 ListenerDescriptions      -- An array of L&lt;VM::EC2::ELB::ListenerDescription&gt;
                              objects.
 LoadBalancerName          -- The name of the ELB
 Policies                  -- The policies of the ELB in the form of a
                              L&lt;VM::EC2::ELB::Policies&gt; object.
 Scheme                    -- Specifies the type of ELB ('internal' is for VPC
                              only.)
 SecurityGroups            -- The security groups the ELB is a member of (VPC
                              only) in the form of L&lt;VM::EC2::SecurityGroup&gt;
                              objects.
 SourceSecurityGroup       -- The security group that the ELB is a member of
 Subnets                   -- Provides an array of VPC subnet objects
                              (L&lt;VM::EC2::VPC::Subnet&gt;) that the ELB is part of.
 VPCId                     -- Provides the ID of the VPC attached to the ELB.
</pre>
<p>&quot;Unimplemented/untested&quot; object methods related to Route 53 (return raw data/ data structures):</p>

<pre> CanonicalHostedZoneName   -- The name of the Amazon Route 53 hosted zone that
                              is associated with the ELB.
 CanonicalHostedZoneNameID -- The ID of the Amazon Route 53 hosted zone name
                              that is associated with the ELB.
</pre>
<p>The following convenience methods are supported;</p>

<pre> active_policies           -- Returns the policies that are actively in use by
                              the ELB in the form of L&lt;VM::EC2::ELB::PolicyDescription&gt;
                              objects.
 all_policies              -- Returns all policies that are associated with the
                              ELB in the form of L&lt;VM::EC2::ELB::PolicyDescription&gt;
                              objects.
 listeners                 -- Provides the L&lt;VM::EC2::ELB::Listener&gt; objects
                              associated with the ELB
</pre> <h2>LIFECYCLE METHODS</h2> <h3>$success = $elb-&gt;delete_load_balancer =head2 $success = $elb-&gt;delete</h3>
<p>This method deletes the ELB. Returns true on success.</p> <h3>$success = $elb-&gt;create_app_cookie_stickiness_policy(-cookie_name=&gt;$cookie_name,-policy_name=&gt;$policy_name)</h3>
<p>Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated cookie. This policy can be associated only with HTTP/HTTPS listeners. Returns true on success.</p> <h3>$success = $elb-&gt;create_lb_cookie_stickiness_policy(-cookie_expiration_period=&gt;$secs,-policy_name=&gt;$name)</h3>
<p>Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners. Returns true on success.</p> <h3>$success = $elb-&gt;create_load_balancer_listeners(-listeners=&gt;\%listener_hash); =head2 $success = $elb-&gt;create_listeners(\%listener_hash);</h3>
<p>Creates one or more listeners on a ELB for the specified port. If a listener with the given port does not already exist, it will be created; otherwise, the properties of the new listener must match the properties of the existing listener. Returns true on success.</p>
<p>The passed argument must either be a VM::EC2::ELB:Listener object (or arrayref of objects) or a hash (or arrayref of hashes) containing the following keys:</p>

<pre> Protocol            -- Value as one of: HTTP, HTTPS, TCP, or SSL
 LoadBalancerPort    -- Value in range 1-65535
 InstancePort        -- Value in range 1-65535
  and optionally:
 InstanceProtocol    -- Value as one of: HTTP, HTTPS, TCP, or SSL
 SSLCertificateId    -- Certificate ID from AWS IAM certificate list
</pre> <h3>$success = $elb-&gt;delete_load_balancer_listeners(-load_balancer_ports=&gt;\@ports) =head2 $success = $elb-&gt;delete_listeners(@ports)</h3>
<p>Deletes listeners from the ELB for the specified port. Returns true on success.</p> <h3>@zones = $elb-&gt;disable_availability_zones_for_load_balancer(-zones=&gt;\@zones) =head2 @zones = $elb-&gt;disable_availability_zones(@zones) =head2 @zones = $elb-&gt;disable_zones(@zones)</h3>
<p>Removes the specified EC2 Availability Zones from the set of configured Availability Zones for the ELB. Returns a series of VM::EC2::AvailabilityZone objects now associated with the ELB.</p> <h3>@zones = $elb-&gt;enable_availability_zones_for_load_balancer(-zones=&gt;\@zones) =head2 @zones = $elb-&gt;enable_availability_zones(@zones) =head2 @zones = $elb-&gt;enable_zones(@zones)</h3>
<p>Adds the specified EC2 Availability Zones to the set of configured Availability Zones for the ELB. Returns a series of VM::EC2::AvailabilityZone objects now associated with the ELB.</p> <h3>@instance_ids = $elb-&gt;register_instances_with_load_balancer(-instances=&gt;\@instance_ids) =head2 @instance_ids = $elb-&gt;register_instances(@instance_ids)</h3>
<p>Adds new instances to the ELB. If the instance is in an availability zone that is not registered with the ELB will be in the OutOfService state. Once the zone is added to the ELB the instance will go into the InService state. Returns an array of instance IDs now associated with the ELB.</p> <h3>@instance_ids = $elb-&gt;deregister_instances_from_load_balancer(-instances=&gt;\@instance_ids) =head2 @instance_ids = $elb-&gt;deregister_instances(@instance_ids)</h3>
<p>Deregisters instances from the ELB. Once the instance is deregistered, it will stop receiving traffic from the ELB. Returns an array of instance IDs now associated with the ELB.</p> <h3>@states = $elb-&gt;describe_instance_health(-instances=&gt;\@instance_ids) =head2 @states = $elb-&gt;describe_instance_health(@instance_ids)</h3>
<p>Provides the current state of the instances of the specified LoadBalancer. If no instances are specified, the state of all the instances for the ELB is returned. Returns an array of VM::EC2::ELB::InstanceState objects.</p> <h3>$success = $elb-&gt;create_load_balancer_policy(-policy_name=&gt;$name,-policy_type_name=&gt;$type_name,-policy_attributes=&gt;\@attrs) =head2 $success = $elb-&gt;create_policy(-policy_name=&gt;$name,-policy_type_name=&gt;$type_name,-policy_attributes=&gt;\@attrs)</h3>
<p>Creates a new policy that contains the necessary attributes depending on the policy type. Policies are settings that are saved for your ELB and that can be applied to the front-end listener, or the back-end application server, depending on your policy type. Returns true on success.</p> <h3>$success = $elb-&gt;delete_load_balancer_policy(-policy_name=&gt;$policy_name) =head2 $success = $elb-&gt;delete_policy($policy_name)</h3>
<p>Deletes a policy from the ELB. The specified policy must not be enabled for any listeners. Returns true on success.</p> <h2>CONFIGURATION METHODS</h2> <h3>$health_check = $elb-&gt;configure_health_check(-healthy_threshold=&gt;$cnt,-interval=&gt;$secs,-target=&gt;$target,-timeout=&gt;$secs,-unhealthy_threshold=&gt;$cnt)</h3>
<p>This method configures the health check for a particular target service.</p>
<p>-target must be in the format Protocol:Port[/PathToPing]: <br/> - Valid Protocol types are: HTTP, HTTPS, TCP, SSL <br/> - Port must be in range 0-65535 <br/> - PathToPing is only applicable to HTTP or HTTPS protocol <br/> types and must be 1024 characters long or fewer.</p>

<pre> ex: HTTP:80/index.html
</pre> <h3>$success = $elb-&gt;create_policy(-policy_name=&gt;$name,-policy_type_name=&gt;$type_name)</h3>
<p>Creates a new policy that contains the necessary attributes depending on the policy type. Returns true on success.</p> <h3>$success = $elb-&gt;set_load_balancer_listener_ssl_certificate(-port=&gt;$port,-cert_id=&gt;$cert_id)</h3>
<p>Sets the certificate that terminates the specified listener's SSL connections. The specified certificate replaces any prior certificate that was used on the same ELB and port. Returns true on success.</p> <h3>$success = $elb-&gt;set_load_balancer_policies_of_listener(-port=&gt;$port,-policy_names=&gt;\@names) =head2 $success = $elb-&gt;set_policies_of_listener(-port=&gt;$port,-policy_names=&gt;\@names)</h3>
<p>Associates, updates, or disables a policy with a listener on the ELB. Multiple policies may be associated with a listener. Returns true on success.</p> <h3>@groups = $elb-&gt;apply_security_groups_to_load_balancer(-security_groups=&gt;\@groups) =head2 @groups = $elb-&gt;apply_security_groups(@groups)</h3>
<p>Associates one or more security groups with your ELB in VPC. The provided security group IDs will override any currently applied security groups. Returns a list of VM::EC2::SecurityGroup objects.</p> <h3>@subnets = $elb-&gt;attach_load_balancer_to_subnets(-subnets=&gt;\@subnets) =head2 @subnets = $elb-&gt;attach_to_subnets(@subnets)</h3>
<p>Adds one or more subnets to the set of configured subnets for the ELB. Returns a series of VM::EC2::VPC::Subnet objects corresponding to the subnets the ELB is now attached to.</p> <h3>@subnets = $elb-&gt;detach_load_balancer_from_subnets(-subnets=&gt;\@subnets) =head2 @subnets = $elb-&gt;detach_from_subnets(@subnets)</h3>
<p>Removes subnets from the set of configured subnets in the VPC for the ELB. Returns a series of VM::EC2::VPC::Subnet objects corresponding to the subnets the ELB is now attached to.</p> <h3>$success = $elb-&gt;set_load_balancer_policies_for_backend_server(-port=&gt;$port,-policy_names=&gt;$names) =head2 $success = $elb-&gt;set_policies_for_backend_server(-port=&gt;$port,-policy_names=&gt;$names)</h3>
<p>Replaces the current set of policies associated with a port on which the back- end server is listening with a new set of policies. After the policies have been created, they can be applied here as a list. At this time, only the back- end server authentication policy type can be applied to the back-end ports; this policy type is composed of multiple public key policies. Returns true on success.</p> <h3>$success = $elb-&gt;add_tags({ Name =&gt; Value[, Name =&gt; Value,...]); =head2 $success = $elb-&gt;add_tags(\%tags);</h3>
<p>Adds tags to the ELB. Up to ten tags can be applied.</p> <h2>INFORMATION METHODS</h2> <h3>$state = $lb-&gt;describe_instance_health(-instances=&gt;\@instances) =head2 $state = $lb-&gt;describe_instance_health(@instances) =head2 $state = $lb-&gt;describe_instance_health</h3>
<p>Returns the current state of the instances registered with the ELB.</p> <h3>@policies = $lb-&gt;describe_load_balancer_policies(-policy_names=&gt;\@names) =head2 @policies = $lb-&gt;describe_load_balancer_policies;</h3> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the Elastic Load Balancer Name.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ELB::HealthCheck VM::EC2::ELB::ListenerDescription VM::EC2::ELB::BackendServerDescription VM::EC2::ELB::Policies</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012-2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
