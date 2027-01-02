---
title: "VM::EC2::ElasticAddress(3)"
name: "vm-ec2-elasticaddress"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-elasticaddress/"
description: "VM::EC2::ElasticAddress – Object describing an Amazon EC2 Elastic Address"
---

<p>VM::EC2::ElasticAddress – Object describing an Amazon EC2 Elastic Address</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  $addr    = $ec2-&gt;allocate_address;
  $ip      = $addr-&gt;publicIp;
  $domain  = $addr-&gt;domain;
  $allId   = $addr-&gt;allocationId;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 elastic address and is returned by by VM::EC2-&gt;<b>allocate_address()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> publicIp      -- Public IP of the address
 domain        -- Type of address, either &quot;standard&quot; or &quot;vpc&quot;
 allocationId  -- For VPC addresses only, an allocation ID
 instanceId    -- If the address is associated with an instance, the
                  ID of that instance.
 associationId -- If the address is a VPC elastic IP, and associated
                  with an instance, then the ID of the association.
</pre>
<p>In addition, the following convenience methods are provided:</p> <h3>$result = $addr-&gt;associate($instance_id)</h3>
<p>Associate this address with the given instance ID or VM::EC2::Instance object. If successful, the result code will be true for an ordinary EC2 Elastic IP,or equal to the associationId for a VPC Elastic IP address.</p> <h3>$result = $addr-&gt;<b>disassociate()</b></h3>
<p>Disassociate this address with any instance it is already associated with. If successful, this method will return true.</p> <h3>$addr-&gt;<b>refresh()</b></h3>
<p>This is an internal function called after <b>associate()</b> and <b>disassociate()</b>, and is used to refresh the address object's contents.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the publicIp.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
