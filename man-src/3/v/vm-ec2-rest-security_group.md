---
title: "VM::EC2::REST::security_group(3)"
name: "vm-ec2-rest-security_group"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-security_group/"
description: "VM::EC2::REST::security_group"
---

<h2>NAME VM::EC2::REST::security_group - Query and manipulate security groups</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':standard';</code></pre><h2>METHODS</h2>
<p>The methods in this section allow you to query and manipulate security groups (firewall rules). See VM::EC2::SecurityGroup for functionality that is available through these objects.</p>
<p>Implemented: <br/> AuthorizeSecurityGroupEgress (EC2-VPC only) <br/> AuthorizeSecurityGroupIngress <br/> CreateSecurityGroup <br/> DeleteSecurityGroup <br/> DescribeSecurityGroups <br/> RevokeSecurityGroupEgress (EC2-VPC only) <br/> RevokeSecurityGroupIngress</p>
<p>Unimplemented: <br/> (none)</p> <h3>@sg = $ec2-&gt;describe_security_groups(@group_ids)</h3> <h3>@sg = $ec2-&gt;describe_security_groups(%args);</h3> <h3>@sg = $ec2-&gt;describe_security_groups(\%filters);</h3>
<p>Searches for security groups (firewall rules) matching the provided filters and return a series of VM::EC2::SecurityGroup objects.</p>
<p>In the named-argument form you can provide the following optional arguments:</p>

<pre> -group_name      A single group name or an arrayref containing a list
                   of names
 -name            Shorter version of -group_name
 -group_id        A single group id (i.e. 'sg-12345') or an arrayref
                   containing a list of ids
 -filter          Filter on tags and other attributes.
</pre>
<p>The -filter argument name can be omitted if there are no other arguments you wish to pass.</p>
<p>The full list of security group filters can be found at: http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeSecurityGroups.html</p> <h3>$group = $ec2-&gt;create_security_group(-group_name=&gt;$name, -group_description=&gt;$description, -vpc_id =&gt; $vpc_id )</h3>
<p>Create a security group. Arguments are:</p>

<pre> -group_name              Name of the security group (required)
 -group_description       Description of the security group (required)
 -vpc_id                  Virtual private cloud security group ID
                           (required for VPC security groups)
</pre>
<p>For convenience, you may use -name and -description as aliases for -group_name and -group_description respectively.</p>
<p>If succcessful, the method returns an object of type VM::EC2::SecurityGroup.</p> <h3>$boolean = $ec2-&gt;delete_security_group($group_id)</h3> <h3>$boolean = $ec2-&gt;delete_security_group(-group_id =&gt; $group_id, -group_name =&gt; $name);</h3>
<p>Delete a security group. Arguments are:</p>

<pre> -group_name              Name of the security group
 -group_id                ID of the security group
</pre>
<p>Either -group_name or -group_id is required. In the single-argument form, the method deletes the security group given by its id.</p>
<p>If succcessful, the method returns true.</p> <h3>$boolean = $ec2-&gt;update_security_group($security_group)</h3>
<p>Add one or more incoming firewall rules to a security group. The rules to add are stored in a VM::EC2::SecurityGroup which is created either by <b>describe_security_groups()</b> or <b>create_security_group()</b>. This method combines the actions AuthorizeSecurityGroupIngress, AuthorizeSecurityGroupEgress, RevokeSecurityGroupIngress, and RevokeSecurityGroupEgress.</p>
<p>For details, see VM::EC2::SecurityGroup. Here is a brief summary:</p>

<pre> $sg = $ec2-&gt;create_security_group(-name=&gt;'MyGroup',-description=&gt;'Example group');
 # TCP on port 80 for the indicated address ranges
 $sg-&gt;authorize_incoming(-protocol  =&gt; 'tcp',
                         -port      =&gt; 80,
                         -source_ip =&gt; ['192.168.2.0/24','192.168.2.1/24'});
 # TCP on ports 22 and 23 from anyone
 $sg-&gt;authorize_incoming(-protocol  =&gt; 'tcp',
                         -port      =&gt; '22..23',
                         -source_ip =&gt; '0.0.0.0/0');
 # ICMP on echo (ping) port from anyone
 $sg-&gt;authorize_incoming(-protocol  =&gt; 'icmp',
                         -port      =&gt; -1,
                         -source_ip =&gt; '0.0.0.0/0');
 # TCP to port 25 (mail) from instances belonging to
 # the &quot;Mail relay&quot; group belonging to user 12345678.
 $sg-&gt;authorize_incoming(-protocol  =&gt; 'tcp',
                         -port      =&gt; 25,
                         -group     =&gt; '12345678/Mail relay');
 $result = $ec2-&gt;update_security_group($sg);
</pre>
<p>or more simply:</p>

<pre> $result = $sg-&gt;update();
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
