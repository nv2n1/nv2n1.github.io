---
title: "VM::EC2::SecurityGroup::IpPermission(3)"
name: "vm-ec2-securitygroup-ippermission"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-securitygroup-ippermission/"
description: "VM::EC2::SecurityGroup::IpPermission – Object describing a firewall rule in an EC2 security group."
---

<p>VM::EC2::SecurityGroup::IpPermission – Object describing a firewall rule in an EC2 security group.</p> <h2>SYNOPSIS</h2>
<pre><code>  $ec2      = VM::EC2-&gt;new(...);
  $sg       = $ec2-&gt;describe_security_groups(-name=&gt;'My Group');
  my @rules = $sg-&gt;ipPermissions;
  for my $rule (@rules) {   # each rule is a VM::EC2::SecurityGroup::IpPermission
         $protocol = $rule-&gt;ipProtocol;
         $fromPort = $rule-&gt;fromPort;
         $toPort   = $rule-&gt;toPort;
         @ranges   = $rule-&gt;ipRanges;
         @groups   = $rule-&gt;groups;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object is used to describe the firewall rules defined within an Amazon EC2 security group. It is returned by the VM::EC2::SecurityGroup object's <b>ipPermissions()</b> and <b>ipPermissionsEgress()</b> methods (these are also known as <b>inbound_permissions()</b> and <b>outbound_permissions()</b>).</p> <h2>METHODS</h2> <h3>$protocol = $rule-&gt;ipProtocol</h3>
<p>Return the IP protocol for this rule: one of &quot;tcp&quot;, &quot;udp&quot; or &quot;icmp&quot;.</p> <h3>$port = $rule-&gt;fromPort</h3>
<p>Start of the port range defined by this rule, or the ICMP type code. This will be a numeric value, like 80, or -1 to indicate all ports/codes.</p> <h3>$port = $rule-&gt;toPort</h3>
<p>End of the port range defined by this rule, or the ICMP type code. This will be a numeric value, like 80, or -1 to indicate all ports/codes.</p> <h3>@ips = $rule-&gt;ipRanges</h3>
<p>This method will return a list of the IP addresses that are allowed to originate or receive traffic, provided that the rule defines IP-based firewall filtering.</p>
<p>Each address is a CIDR (classless internet domain routing) address in the form a.b.c.d/n, such as 10.23.91.0/24 (http://en.wikipedia.org/wiki/Classless_Inter-Domain_Routing). The &quot;any&quot; address is in the form 0.0.0.0/0.</p> <h3>@groups = $rule-&gt;groups</h3>
<p>This method will return a list of the security groups that are allowed to originate or receive traffic from instances assigned to this security group, provided that the rule defines group-based traffic filtering.</p>
<p>Each returned object is a VM::EC2::SecurityGroup::GroupPermission, not a VM::EC2::SecurityGroup. The reason for this is that these traffic filtering groups can include security groups owned by other accounts</p>
<p>The GroupPermission objects define the methods <b>userId()</b>, <b>groupId()</b> and <b>groupName()</b>.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the rule using the following templates:</p>
<p>TCP port 22 open to any host:</p>

<pre> &quot;tcp(22..22) FROM CIDR 0.0.0.0/0&quot;
</pre>
<p>TCP ports 23 through 39 open to the two class C networks 192.168.0.* and 192.168.1.*:</p>

<pre> &quot;tcp(23..29) FROM CIDR 192.168.0.0/24,192.168.1.0/24&quot;
</pre>
<p>UDP port 80 from security group &quot;default&quot; owned by you and the group named &quot;farmville&quot; owned by user 9999999:</p>

<pre> &quot;udp(80..80) GRPNAME default,9999999/farmville&quot;
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::SecurityGroup VM::EC2::SecurityGroup::IpPermission VM::EC2::SecurityGroup::GroupPermission</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
