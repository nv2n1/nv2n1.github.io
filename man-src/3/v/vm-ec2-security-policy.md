---
title: "VM::EC2::Security::Policy(3)"
name: "vm-ec2-security-policy"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-security-policy/"
description: "VM::EC2::Security::Policy – Simple IAM policy generator for EC2"
---

<p>VM::EC2::Security::Policy -- Simple IAM policy generator for EC2</p> <h2>SYNOPSIS</h2>
<pre><code> my $policy = VM::EC2::Security::Policy-&gt;new;
 $policy-&gt;allow('Describe*','CreateVolume','delete_volume');
 $policy-&gt;deny('DescribeVolumes');
 print $policy-&gt;as_string;</code></pre><h2>DESCRIPTION</h2>
<p>This is a very simple Identity and Access Management (IAM) policy statement generator that works sufficiently well to create policies to control access EC2 resources. It is not fully general across all AWS services.</p> <h2>METHODS</h2>
<p>This section describes the methods available to VM::EC2::Security::Policy. You will create a new, empty, policy using <b>new()</b>, grant access to EC2 actions using <b>allow()</b>, and deny access to EC2 actions using <b>deny()</b>. When you are done, either call <b>as_string()</b>, or just use the policy object in a string context, to get a properly-formatted policy string.</p>
<p><b>allow()</b> and <b>deny()</b> return the modified object, allowing you to chain methods. For example:</p>

<pre> my $p = VM::EC2::Security::Policy-&gt;new
             -&gt;allow('Describe*')
             -&gt;deny('DescribeImages','DescribeInstances');
 print $p;
</pre> <h3>$policy = VM::EC2::Security::Policy-&gt;<b>new()</b></h3>
<p>This class method creates a new, empty policy object. The default policy object denies all access to EC2 resources.</p> <h3>$policy-&gt;allow('action1','action2','action3',...)</h3>
<p>Grant access to the listed EC2 actions. You may specify actions using Amazon's MixedCase notation (e.g. &quot;DescribeInstances&quot;), or using VM::EC2's more Perlish underscore notation (e.g. &quot;describe_instances&quot;). You can find the list of actions in VM::EC2, or in the Amazon API documentation at http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/OperationList-query.html.</p>
<p>The &quot;*&quot; wildcard allows you to indicate a series of matching operations. For example, to allow all Describe operations:</p>

<pre> $policy-&gt;allow('Describe*')
</pre>
<p>As described earlier, <b>allow()</b> returns the object, making it easy to chain methods.</p> <h3>$policy-&gt;deny('action1','action2','action3',...)</h3>
<p>Similar to <b>allow()</b>, but in this case denies access to certain actions. Deny statements take precedence over allow statements.</p>
<p>As described earlier, <b>deny()</b> returns the object, making it easy to chain methods.</p> <h3>$string = $policy-&gt;as_string</h3>
<p>Converts the policy into a JSON string that can be passed to VM::EC2-&gt;<b>get_federation_token()</b>, or other AWS libraries.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate into the policy JSON string using <b>as_string()</b>.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
