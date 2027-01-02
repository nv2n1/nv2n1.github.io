---
title: "VM::EC2::SecurityGroup::GroupPermission(3)"
name: "vm-ec2-securitygroup-grouppermission"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-securitygroup-grouppermission/"
description: "VM::EC2::SecurityGroup::GroupPermission – Object describing an authorized group within a security group firewall rule"
---

<p>VM::EC2::SecurityGroup::GroupPermission – Object describing an authorized group within a security group firewall rule</p> <h2>SYNOPSIS</h2>
<pre><code>  $ec2      = VM::EC2-&gt;new(...);
  $sg       = $ec2-&gt;describe_security_groups(-name=&gt;'My Group');
  @rules = $sg-&gt;ipPermissions;
  $rule  = $rules[0];
  @groups = $rule-&gt;groups;
  for my $g (@groups) {
    $userId = $g-&gt;userId;
    $name   = $g&gt;groupName;
    $id     = $g-&gt;groupId;
    $group_object = $g-&gt;security_group;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object describes a security group whose instances are granted permission to exchange data traffic with another group of instances. It is returned by the <b>groups()</b> method of VM::EC2::SecurityGroup::ipPermission.</p>
<p>Note that this object is not the same as a bona fide VM::EC2::SecurityGroup, which has access to the group's firewall rules. This object contains just the name, id and owner of a group used within a firewall rule. For groups that belong to you, you can get the full VM::EC2::SecurityGroup object by calling the <b>security_group()</b> method. These details are not available to groups that belong to other accounts.</p> <h2>METHODS</h2> <h3>$id = $group-&gt;groupId</h3>
<p>Return the group's unique ID.</p> <h3>$id = $group-&gt;userId</h3>
<p>Return the account ID of the owner of this group.</p> <h3>$id = $group-&gt;groupName</h3>
<p>Return this group's name.</p> <h3>$string = $group-&gt;short_name</h3>
<p>Return a string for use in string overloading. See &quot;STRING OVERLOADING&quot;.</p> <h3>$sg = $group-&gt;security_group</h3>
<p>For groups that belong to the current account, calls VM::EC2-&gt;<b>describe_security_groups()</b> to turn the group name into a VM::EC2::SecurityGroup. For groups that belong to a different account, will return undef, since <b>describe_security_groups()</b> on other accounts is not allowed by Amazon.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the user id and group name in the form &quot;userId/groupName&quot; for groups that belong to other accounts, and the groupName alone in the case of groups that belong to you.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::SecurityGroup VM::EC2::SecurityGroup::IpPermission</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
