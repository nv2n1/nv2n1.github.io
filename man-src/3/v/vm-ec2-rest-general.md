---
title: "VM::EC2::REST::general(3)"
name: "vm-ec2-rest-general"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-general/"
description: "VM::EC2::REST::general"
---

<pre><code> use VM::EC2 'general';</code></pre><h2>METHODS</h2>
<p>These are EC2 methods that Amazon calls &quot;general&quot;.</p>
<p>Implemented: <br/> GetConsoleOutput <br/> DescribeAccountAttributes</p>
<p>Unimplemented: <br/> (none)</p> <h3>$output = $ec2-&gt;get_console_output(-instance_id=&gt;'i-12345')</h3> <h3>$output = $ec2-&gt;get_console_output('i-12345');</h3>
<p>Returns the console output of the indicated instance. The output is actually a VM::EC2::ConsoleOutput object, but it is overloaded so that when treated as a string it will appear as a large text string containing the console output. When treated like an object it provides <b>instanceId()</b> and <b>timestamp()</b> methods.</p> <h3>@attrs = $ec2-&gt;describe_account_attributes(-attribute_name =&gt; \@attr_list)</h3> <h3>@attrs = $ec2-&gt;describe_account_attributes(@attr_list)</h3> <h3>@attrs = $ec2-&gt;describe_account_attributes($attr)</h3>
<p>Describes the specified attribute of your AWS account.</p>
<p>Require Argument:</p>

<pre> -attribute_name              The attribute to describe
    Supported attributes:
      supported-platforms     Whether your account can launch instances into EC2-Classic
                              and EC2-VPC, or only into EC2-VPC. For more information,
                              see http://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-supported-platforms.html
      default-vpc             ID of the default VPC for your account, or none. For more information, see
                              http://docs.aws.amazon.com/AmazonVPC/latest/UserGuide/default-vpc.html
</pre>
<p>Returns an array of VM::EC2::AccountAttributes objects.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
