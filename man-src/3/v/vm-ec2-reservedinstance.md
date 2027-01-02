---
title: "VM::EC2::ReservedInstance(3)"
name: "vm-ec2-reservedinstance"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance/"
description: "VM::EC2::ReservedInstance – Object describing an Amazon EC2 reserved instance"
---

<p>VM::EC2::ReservedInstance – Object describing an Amazon EC2 reserved instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @offerings = $ec2-&gt;describe_reserved_instances();
  for my $o (@offerings) {
    print $o-&gt;reservedInstancesId,"\n";
    print $o-&gt;instanceType,"\n";
    print $o-&gt;availabilityZone,"\n";
    print $o-&gt;start,"\n";
    print $o-&gt;duration,"\n";
    print $o-&gt;fixedPrice,"\n";
    print $o-&gt;usagePrice,"\n";
    print $o-&gt;instanceCount,"\n";
    print $o-&gt;productDescription,"\n";
    print $o-&gt;state,"\n";
    print $o-&gt;instanceTenancy,"\n";
    print $o-&gt;currencyCode,"\n";
    $tags = $o-&gt;tags;
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance reservation that you have purchased, as returned by VM::EC2-&gt;describe_reserved_instances().</p><h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> reservedInstancesId -- ID of this reserved instance contract
 
 instanceType        -- The instance type on which these reserved
                         instance can be used.
 availabilityZone    -- The availability zone in which these reserved
                         instances can be used.
 start               -- The date and time that this contract was established.
 duration            -- The duration of this contract, in seconds.
 fixedPrice          -- The purchase price of the reserved instance for the indicated
                         version.
 usagePrice          -- The usage price of the reserved instance, per hour.
 instanceCount       -- The number of instances that were purchased under this contract.
 productDescription  -- The reserved instance description. One of  &quot;Linux/UNIX&quot;,
                         &quot;Linux/UNIX (Amazon VPC)&quot;, &quot;Windows&quot;, and &quot;Windows (Amazon VPC)&quot;
 state               -- The state of the reserved instance purchase. One of &quot;payment-pending&quot;,
                         &quot;active&quot;, &quot;payment-failed&quot;, and &quot;retired&quot;.
 tagSet              -- Tags for this reserved instance set. More conveniently accessed via
                         the tags(), add_tags() and delete_tags() methods.
 instanceTenancy     -- The tenancy of the reserved instance (VPC only).
 currencyCode        -- The currency of the reserved instance offering prices.
</pre>
<p>This object supports the various tag manipulation methods described in VM::EC2::Generic. In addition it supports the following methods:</p> <h3>$status = $reserved_instance-&gt;current_status</h3>
<p>Refreshes the object and returns its state, one of &quot;payment-pending&quot;, &quot;active&quot;, &quot;payment-failed&quot;, and &quot;retired&quot;. You can use this to monitor the progress of a purchase.</p> <h3>$reserved_instance-&gt;refresh</h3>
<p>Calls VM::EC2-&gt;<b>describe_reserved_instances()</b> to refresh the object against current information in Amazon.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the reservedInstancesId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::ReservedInstances::Offering</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
