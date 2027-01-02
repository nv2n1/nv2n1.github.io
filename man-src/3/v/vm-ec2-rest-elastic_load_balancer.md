---
title: "VM::EC2::REST::elastic_load_balancer(3)"
name: "vm-ec2-rest-elastic_load_balancer"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-elastic_load_balancer/"
description: "VM::EC2::REST::elastic_load_balancer"
---

<h2>NAME VM::EC2::REST::elastic_load_balancer - Elastic Load Balancers</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':elb';</code></pre><h2>METHODS</h2>
<p>The methods in this module allow you to retrieve information about Elastic Load Balancers, create new ELBs, and change the properties of the ELBs.</p>
<p>Implemented: <br/> AddTags <br/> ApplySecurityGroupsToLoadBalancer <br/> AttachLoadBalancerToSubnets <br/> ConfigureHealthCheck <br/> CreateAppCookieStickinessPolicy <br/> CreateLBCookieStickinessPolicy <br/> CreateLoadBalancer <br/> CreateLoadBalancerListeners <br/> CreateLoadBalancerPolicy <br/> DeleteLoadBalancer <br/> DeleteLoadBalancerListeners <br/> DeleteLoadBalancerPolicy <br/> DeregisterInstancesFromLoadBalancer <br/> DescribeInstanceHealth <br/> DescribeLoadBalancerAttributes <br/> DescribeLoadBalancerPolicies <br/> DescribeLoadBalancerPolicyTypes <br/> DescribeLoadBalancers <br/> DescribeTags <br/> DetachLoadBalancerFromSubnets <br/> DisableAvailabilityZonesForLoadBalancer <br/> EnableAvailabilityZonesForLoadBalancer <br/> ModifyLoadBalancerAttributes <br/> RegisterInstancesWithLoadBalancer <br/> RemoveTags <br/> SetLoadBalancerListenerSSLCertificate <br/> SetLoadBalancerPoliciesForBackendServer <br/> SetLoadBalancerPoliciesOfListener</p>
<p>Unimplemented: <br/> (none)</p>
<p>The primary object manipulated by these methods is VM::EC2::ELB. Please see the VM::EC2::ELB manual page</p> <h3>$success = $ec2-&gt;tag_load_balancer(-load_balancer_names =&gt; $name, -tags =&gt; { key =&gt; value, [key2 =&gt; value2], ... })</h3>
<p>Adds one or more tags for the specified load balancer. Each load balancer can have a maximum of 10 tags. Each tag consists of a key and an optional value.</p>
<p>Tag keys must be unique for each load balancer. If a tag with the same key is already associated with the load balancer, this action will update the value of the key.</p>
<p>Arguments:</p>

<pre> -load_balancer_names    The name of the load balancer to tag. You can specify a
                         maximum of one load balancer name.
 -tags                   Hashref of tag key/value pairs.
</pre>
<p>Returns true on success.</p> <h3>%tags = $ec2-&gt;describe_load_balancer_tags(-load_balancer_name=&gt;\@names)</h3> <h3>%tags = $ec2-&gt;describe_load_balancer_tags(@names)</h3>
<p>Describes the tags associated with one or more load balancers.</p>
<p>Arguments:</p>

<pre> -load_balancer_names    The name of the load balancers to retrieve tags for.
</pre>
<p>Returns a hash of hashes in this format:</p>
<p>{ <br/> 'LBName' =&gt; <br/> { <br/> TagName =&gt; TagValue, <br/> TagName =&gt; TagValue, <br/> } }</p> <h3>$success = $ec2-&gt;remove_load_balancer_tags(-load_balancer_names =&gt; $name, -tags =&gt; [ name1,[name2,name3,...] ])</h3> <h3>$success = $ec2-&gt;remove_load_balancer_tags(-load_balancer_names =&gt; $name, -tags =&gt; $tag)</h3> <h3>$attrs = $ec2-&gt;describe_load_balancer_attributes(-load_balancer_name =&gt; $name)</h3>
<p>Returns detailed information about all of the attributes associated with the specified load balancer.</p>
<p>Arguments:</p>

<pre>    -load_balancer_name     Name of the ELB to return information on.
</pre>
<p>Returns a VM::EC2::ELB::Attributes object.</p> <h3>$attr = $ec2-&gt;modify_load_balancer_attributes(%args)</h3>
<p>Modifies the attributes of a specified load balancer.</p>
<p>Arguments:</p>

<pre> -load_balancer_name        Name of the ELB to change attributes on. (Required)
</pre>
<p>One or more of the following arguments are required:</p>

<pre> -access_log                A hashref of attribute values for AccessLog
                            ex: -access_log =&gt; { Enabled =&gt; 'false' }
 -connection_draining       A hashref of attribute values for ConnectionDraining
                            ex: -connection_draining =&gt; { Enabled =&gt; 'false' }
 -connection_settings       A hashref of attribute values for ConnectionSettings
                            ex: -connection_settings =&gt; { IdleTimeout =&gt; 30 }
 -cross_zone_load_balancing A hashref of attribute values for
                            CrossZoneLoadBalancing.  ex:
                            -cross_zone_load_balancing =&gt; { Enabled =&gt; 'true' }
</pre>
<p>Returns a VM::EC2::ELB::Attributes object.</p> <h3>@lbs = $ec2-&gt;describe_load_balancers(-load_balancer_name=&gt;\@names)</h3> <h3>@lbs = $ec2-&gt;describe_load_balancers(@names)</h3>
<p>Provides detailed configuration information for the specified ELB(s).</p>
<p>Optional parameters are:</p>

<pre>    -load_balancer_names     Name of the ELB to return information on. 
                             This can be a string scalar, or an arrayref.
    -lb_name,-lb_names,      
      -load_balancer_name    Aliases for -load_balancer_names
</pre>
<p>Returns a series of VM::EC2::ELB objects.</p> <h3>$success = $ec2-&gt;delete_load_balancer(-load_balancer_name=&gt;$name)</h3> <h3>$success = $ec2-&gt;delete_load_balancer($name)</h3>
<p>Deletes the specified ELB.</p>
<p>Arguments:</p>

<pre> -load_balancer_name    -- The name of the ELB to delete
 -lb_name               -- Alias for -load_balancer_name
</pre>
<p>Returns true on successful deletion. NOTE: This API call will return success regardless of existence of the ELB.</p> <h3>$healthcheck = $ec2-&gt;configure_health_check(-load_balancer_name =&gt; $name, -healthy_threshold =&gt; $cnt, -interval =&gt; $secs, -target =&gt; $target, -timeout =&gt; $secs, -unhealthy_threshold =&gt; $cnt)</h3>
<p>Defines an application healthcheck for the instances.</p>
<p>All Parameters are required.</p>

<pre>    -load_balancer_name    Name of the ELB.
    -healthy_threashold    Specifies the number of consecutive health probe successes 
                           required before moving the instance to the Healthy state.
    -interval              Specifies the approximate interval, in seconds, between 
                           health checks of an individual instance.
    -target                Must be a string in the form: Protocol:Port[/PathToPing]
                            - Valid Protocol types are: HTTP, HTTPS, TCP, SSL
                            - Port must be in range 1-65535
                            - PathToPing is only applicable to HTTP or HTTPS protocol
                              types and must be 1024 characters long or fewer.
    -timeout               Specifies the amount of time, in seconds, during which no
                           response means a failed health probe.
    -unhealthy_threashold  Specifies the number of consecutive health probe failures
                           required before moving the instance to the Unhealthy state.
    -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns a VM::EC2::ELB::HealthCheck object.</p> <h3>$success = $ec2-&gt;create_app_cookie_stickiness_policy(-load_balancer_name =&gt; $name, -cookie_name =&gt; $cookie, -policy_name =&gt; $policy)</h3>
<p>Generates a stickiness policy with sticky session lifetimes that follow that of an application-generated cookie. This policy can be associated only with HTTP/HTTPS listeners.</p>
<p>Required arguments:</p>

<pre>    -load_balancer_name    Name of the ELB.
    -cookie_name           Name of the application cookie used for stickiness.
    -policy_name           The name of the policy being created. The name must
                           be unique within the set of policies for this ELB. 
    -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns true on successful execution.</p> <h3>$success = $ec2-&gt;create_lb_cookie_stickiness_policy(-load_balancer_name =&gt; $name, -cookie_expiration_period =&gt; $secs, -policy_name =&gt; $policy)</h3>
<p>Generates a stickiness policy with sticky session lifetimes controlled by the lifetime of the browser (user-agent) or a specified expiration period. This policy can be associated only with HTTP/HTTPS listeners.</p>
<p>Required arguments:</p>

<pre>    -load_balancer_name         Name of the ELB.
    -cookie_expiration_period   The time period in seconds after which the
                                cookie should be considered stale. Not
                                specifying this parameter indicates that the
                                sticky session will last for the duration of
                                the browser session.  OPTIONAL
    -policy_name                The name of the policy being created. The name
                                must be unique within the set of policies for 
                                this ELB. 
    -lb_name                    Alias for -load_balancer_name
</pre>
<p>Returns true on successful execution.</p> <h3>$lb = $ec2-&gt;create_load_balancer(-load_balancer_name =&gt; $name, -listeners =&gt; \@listeners, -availability_zones =&gt; \@zones, -scheme =&gt; $scheme, )</h3>
<p>Creates a new ELB.</p>
<p>Required arguments:</p>

<pre>    -load_balancer_name         Name of the ELB.
    -listeners                  Must either be a L&lt;VM::EC2::ELB:Listener&gt; object
                                (or arrayref of objects) or a hashref (or arrayref
                                of hashrefs) containing the following keys:
              Protocol            -- Value as one of: HTTP, HTTPS, TCP, or SSL
              LoadBalancerPort    -- Value in range 1-65535
              InstancePort        -- Value in range 1-65535
                and optionally:
              InstanceProtocol    -- Value as one of: HTTP, HTTPS, TCP, or SSL
              SSLCertificateId    -- Certificate ID from AWS IAM certificate list
    -availability_zones    Literal string or array of strings containing valid
                           availability zones.  Optional if subnets are
                           specified in a VPC usage scenario.
</pre>
<p>Optional arguments:</p>

<pre>    -scheme                The type of ELB.  By default, Elastic Load Balancing
                           creates an Internet-facing LoadBalancer with a
                           publicly resolvable DNS name, which resolves to
                           public IP addresses.  Specify the value 'internal'
                           for this option to create an internal LoadBalancer
                           with a DNS name that resolves to private IP addresses.
                           This option is only available in a VPC.
    -security_groups       The security groups assigned to your ELB within your
                           VPC.  String or arrayref.
    -subnets               A list of subnet IDs in your VPC to attach to your
                           ELB.  String or arrayref.  REQUIRED if availability
                           zones are not specified above.
    -tags                  A list of tags to assign to the load balancer.
                           Hashref of tag key/value pairs.
                           ex: { Name =&gt; Value, Name =&gt; Value, ... }
</pre>
<p>Argument aliases:</p>

<pre>    -zones                 Alias for -availability_zones
    -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns a VM::EC2::ELB object if successful.</p> <h3>$success = $ec2-&gt;create_load_balancer_listeners(-load_balancer_name =&gt; $name, -listeners =&gt; \@listeners)</h3>
<p>Creates one or more listeners on a ELB for the specified port. If a listener with the given port does not already exist, it will be created; otherwise, the properties of the new listener must match the properties of the existing listener.</p>

<pre> -listeners    Must either be a L&lt;VM::EC2::ELB:Listener&gt; object (or arrayref of
               objects) or a hash (or arrayref of hashes) containing the
               following keys:
             Protocol            -- Value as one of: HTTP, HTTPS, TCP, or SSL
             LoadBalancerPort    -- Value in range 1-65535
             InstancePort        -- Value in range 1-65535
              and optionally:
             InstanceProtocol    -- Value as one of: HTTP, HTTPS, TCP, or SSL
             SSLCertificateId    -- Certificate ID from AWS IAM certificate list
 -lb_name      Alias for -load_balancer_name
</pre>
<p>Returns true on successful execution.</p> <h3>$success = $ec2-&gt;delete_load_balancer_listeners(-load_balancer_name =&gt; $name, -load_balancer_ports =&gt; \@ports)</h3>
<p>Deletes listeners from the ELB for the specified port.</p>
<p>Arguments:</p>

<pre> -load_balancer_name     The name of the ELB
 -load_balancer_ports    An arrayref of strings or literal string containing
                         the port numbers.
 -ports                  Alias for -load_balancer_ports
 -lb_name                Alias for -load_balancer_name
</pre>
<p>Returns true on successful execution.</p> <h3>@z = $ec2-&gt;disable_availability_zones_for_load_balancer(-load_balancer_name =&gt; $name, -availability_zones =&gt; \@zones)</h3>
<p>Removes the specified EC2 Availability Zones from the set of configured Availability Zones for the ELB. There must be at least one Availability Zone registered with a LoadBalancer at all times. Instances registered with the ELB that are in the removed Availability Zone go into the OutOfService state.</p>
<p>Arguments:</p>

<pre> -load_balancer_name    The name of the ELB
 -availability_zones    Arrayref or literal string of availability zone names
                        (ie. us-east-1a)
 -zones                 Alias for -availability_zones
 -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns an array of VM::EC2::AvailabilityZone objects now associated with the ELB.</p> <h3>@z = $ec2-&gt;enable_availability_zones_for_load_balancer(-load_balancer_name =&gt; $name, -availability_zones =&gt; \@zones)</h3>
<p>Adds one or more EC2 Availability Zones to the ELB. The ELB evenly distributes requests across all its registered Availability Zones that contain instances.</p>
<p>Arguments:</p>

<pre> -load_balancer_name    The name of the ELB
 -availability_zones    Array or literal string of availability zone names
                        (ie. us-east-1a)
 -zones                 Alias for -availability_zones
 -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns an array of VM::EC2::AvailabilityZone objects now associated with the ELB.</p> <h3>@i = $ec2-&gt;register_instances_with_load_balancer(-load_balancer_name =&gt; $name, -instances =&gt; \@instance_ids)</h3>
<p>Adds new instances to the ELB. If the instance is in an availability zone that is not registered with the ELB will be in the OutOfService state. Once the zone is added to the ELB the instance will go into the InService state.</p>
<p>Arguments:</p>

<pre> -load_balancer_name    The name of the ELB
 -instances             An arrayref or literal string of Instance IDs.
 -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns an array of instances now associated with the ELB in the form of VM::EC2::Instance objects.</p> <h3>@i = $ec2-&gt;deregister_instances_from_load_balancer(-load_balancer_name =&gt; $name, -instances =&gt; \@instance_ids)</h3>
<p>Deregisters instances from the ELB. Once the instance is deregistered, it will stop receiving traffic from the ELB.</p>
<p>Arguments:</p>

<pre> -load_balancer_name    The name of the ELB
 -instances             An arrayref or literal string of Instance IDs.
 -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns an array of instances now associated with the ELB in the form of VM::EC2::Instance objects.</p> <h3>$success = $ec2-&gt;set_load_balancer_listener_ssl_certificate(-load_balancer_name =&gt; $name, -load_balancer_port =&gt; $port, -ssl_certificate_id =&gt; $cert_id)</h3>
<p>Sets the certificate that terminates the specified listener's SSL connections. The specified certificate replaces any prior certificate that was used on the same ELB and port.</p>
<p>Required arguments:</p>

<pre> -load_balancer_name    The name of the the ELB.
 -load_balancer_port    The port that uses the specified SSL certificate.
 -ssl_certificate_id    The ID of the SSL certificate chain to use.  See the
                        AWS Identity and Access Management documentation under
                        Managing Server Certificates for more information.
</pre>
<p>Alias arguments:</p>

<pre> -lb_name    Alias for -load_balancer_name
 -port       Alias for -load_balancer_port
 -cert_id    Alias for -ssl_certificate_id
</pre>
<p>Returns true on successful execution.</p> <h3>@states = $ec2-&gt;describe_instance_health(-load_balancer_name =&gt; $name, -instances =&gt; \@instance_ids)</h3>
<p>Returns the current state of the instances of the specified LoadBalancer. If no instances are specified, the state of all the instances for the ELB is returned.</p>
<p>Required arguments:</p>

<pre>    -load_balancer_name     The name of the ELB
</pre>
<p>Optional parameters:</p>

<pre>    -instances              Literal string or arrayref of Instance IDs
    -lb_name                Alias for -load_balancer_name
    -instance_id            Alias for -instances
</pre>
<p>Returns an array of VM::EC2::ELB::InstanceState objects.</p> <h3>$success = $ec2-&gt;create_load_balancer_policy(-load_balancer_name =&gt; $name, -policy_name =&gt; $policy, -policy_type_name =&gt; $type_name, -policy_attributes =&gt; \@attrs)</h3>
<p>Creates a new policy that contains the necessary attributes depending on the policy type. Policies are settings that are saved for your ELB and that can be applied to the front-end listener, or the back-end application server, depending on your policy type.</p>
<p>Required Arguments:</p>

<pre> -load_balancer_name   The name associated with the LoadBalancer for which the
                       policy is being created. This name must be unique within
                       the client AWS account.
 -policy_name          The name of the ELB policy being created. The name must
                       be unique within the set of policies for this ELB.
 -policy_type_name     The name of the base policy type being used to create
                       this policy. To get the list of policy types, use the
                       describe_load_balancer_policy_types function.
</pre>
<p>Optional Arguments:</p>

<pre> -policy_attributes    or hashref containing AttributeName and AttributeValue
                         or
                       Arrayref of VM::EC2::ELB::PolicyAttribute object or single object
 -lb_name              Alias for -load_balancer_name
</pre>
<p>Returns true if successful.</p> <h3>$success = $ec2-&gt;delete_load_balancer_policy(-load_balancer_name =&gt; $name, -policy_name =&gt; $policy)</h3>
<p>Deletes a policy from the ELB. The specified policy must not be enabled for any listeners.</p>
<p>Arguments:</p>

<pre> -load_balancer_name    The name of the ELB
 -policy_name           The name of the ELB policy
 -lb_name               Alias for -load_balancer_name
</pre>
<p>Returns true if successful.</p> <h3>@policy_descs = $ec2-&gt;describe_load_balancer_policies(-load_balancer_name =&gt; $name, -policy_names =&gt; \@names)</h3>
<p>Returns detailed descriptions of ELB policies. If you specify an ELB name, the operation returns either the descriptions of the specified policies, or descriptions of all the policies created for the ELB. If you don't specify a ELB name, the operation returns descriptions of the specified sample policies, or descriptions of all the sample policies. The names of the sample policies have the ELBSample- prefix.</p>
<p>Optional Arguments:</p>

<pre> -load_balancer_name  The name of the ELB.
 -policy_names        The names of ELB policies created or ELB sample policy names.
 -lb_name             Alias for -load_balancer_name
</pre>
<p>Returns an array of VM::EC2::ELB::PolicyDescription objects if successful.</p> <h3>@policy_types = $ec2-&gt;describe_load_balancer_policy_types(-policy_type_names =&gt; \@names)</h3>
<p>Returns meta-information on the specified ELB policies defined by the Elastic Load Balancing service. The policy types that are returned from this action can be used in a create_load_balander_policy call to instantiate specific policy configurations that will be applied to an ELB.</p>
<p>Required arguemnts:</p>

<pre> -load_balancer_name    The name of the ELB.
</pre>
<p>Optional arguments:</p>

<pre> -policy_type_names    Literal string or arrayref of policy type names
 -names                Alias for -policy_type_names
</pre>
<p>Returns an array of VM::EC2::ELB::PolicyTypeDescription objects if successful.</p> <h3>$success = $ec2-&gt;set_load_balancer_policies_of_listener(-load_balancer_name =&gt; $name, -load_balancer_port =&gt; $port, -policy_names =&gt; \@names)</h3>
<p>Associates, updates, or disables a policy with a listener on the ELB. Multiple policies may be associated with a listener.</p>
<p>Required arguments:</p>

<pre> -load_balancer_name    The name associated with the ELB.
 -load_balancer_port    The external port of the LoadBalancer with which this
                        policy applies to.
 -policy_names          List of policies to be associated with the listener.
                        Currently this list can have at most one policy. If the
                        list is empty, the current policy is removed from the
                        listener.  String or arrayref.
</pre>
<p>Returns true if successful.</p> <h3>@sgs = $ec2-&gt;apply_security_groups_to_load_balancer(-load_balancer_name =&gt; $name, -security_groups =&gt; \@groups)</h3>
<p>Associates one or more security groups with your ELB in VPC. The provided security group IDs will override any currently applied security groups.</p>
<p>Required arguments:</p>

<pre> -load_balancer_name The name associated with the ELB.
 -security_groups    A list of security group IDs to associate with your ELB in
                     VPC. The security group IDs must be provided as the ID and
                     not the security group name (For example, sg-123456).
                     String or arrayref.
</pre>
<p>Returns a series of VM::EC2::SecurityGroup objects.</p> <h3>@subnets = $ec2-&gt;attach_load_balancer_to_subnets(-load_balancer_name =&gt; $name, -subnets =&gt; \@subnets)</h3>
<p>Adds one or more subnets to the set of configured subnets for the ELB.</p>
<p>Required arguments:</p>

<pre> -load_balancer_name    The name associated with the ELB.
 -subnets               A list of subnet IDs to add for the ELB.  String or
                        arrayref.
</pre>
<p>Returns a series of VM::EC2::VPC::Subnet objects corresponding to the subnets the ELB is now attached to.</p> <h3>@subnets = $ec2-&gt;detach_load_balancer_from_subnets(-load_balancer_name =&gt; $name, -subnets =&gt; \@subnets)</h3>
<p>Removes subnets from the set of configured subnets in the VPC for the ELB.</p>
<p>Required arguments:</p>

<pre> -load_balancer_name    The name associated with the ELB.
 -subnets               A list of subnet IDs to add for the ELB.  String or
                        arrayref.
</pre>
<p>Returns a series of VM::EC2::VPC::Subnet objects corresponding to the subnets the ELB is now attached to.</p> <h3>$success = $ec2-&gt;set_load_balancer_policies_for_backend_server(-instance_port =&gt; $port, -load_balancer_name =&gt; $name, -policy_names =&gt; \@policies)</h3>
<p>Replaces the current set of policies associated with a port on which the back- end server is listening with a new set of policies. After the policies have been created, they can be applied here as a list. At this time, only the back- end server authentication policy type can be applied to the back-end ports; this policy type is composed of multiple public key policies.</p>
<p>Required arguments:</p>

<pre> -load_balancer_name    The name associated with the ELB.
 -instance_port         The port number associated with the back-end server.
 -policy_names          List of policy names to be set. If the list is empty,
                        then all current polices are removed from the back-end
                        server.
</pre>
<p>Aliases:</p>

<pre> -port      Alias for -instance_port
 -lb_name   Alias for -load_balancer_name
</pre>
<p>Returns true if successful.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;. Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc. Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
