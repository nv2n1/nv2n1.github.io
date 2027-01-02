---
title: "VM::EC2::ReservedInstance::Offering(3)"
name: "vm-ec2-reservedinstance-offering"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance-offering/"
description: "VM::EC2::ReservedInstance::Offering – Object describing an Amazon EC2 reserved instance offering"
---

<p>VM::EC2::ReservedInstance::Offering – Object describing an Amazon EC2 reserved instance offering</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @offerings = $ec2-&gt;describe_reserved_instances_offerings();
  for my $o (@offerings) {
    print $o-&gt;reservedInstancesOfferingId,"\n";
    print $o-&gt;instanceType,"\n";
    print $o-&gt;availabilityZone,"\n";
    print $o-&gt;duration,"\n";
    print $o-&gt;fixedPrice,"\n";
    print $o-&gt;usagePrice,"\n";
    print $o-&gt;productDescription,"\n";
    print $o-&gt;instanceTenancy,"\n";
    print $o-&gt;currencyCode,"\n";
  }
 # purchase the first one
 $offerings[0]-&gt;purchase() &amp;&amp; print "offer purchased\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance offering, as returned by VM::EC2-&gt;describe_reserved_instances_offerings.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> reservedInstancesOfferingId -- ID of this offer
 
 instanceType                -- The instance type on which this reserved
                                 instance can be used.
 availabilityZone            -- The availability zone in which this reserved
                                 instance can be used.
 duration                    -- The duration of the reserved instance contract, in seconds.
 fixedPrice                  -- The purchase price of the reserved instance for the indicated
                                 version.
 usagePrice                  -- The usage price of the reserved instance, per hour.
 productDescription          -- The reserved instance description. One of  &quot;Linux/UNIX&quot;,
                                 &quot;Linux/UNIX (Amazon VPC)&quot;, &quot;Windows&quot;, and &quot;Windows (Amazon
                                   VPC)&quot;
 instanceTenancy             -- The tenancy of the reserved instance (VPC only).
 currencyCode                -- The currency of the reserved instance offering prices.
</pre>
<p>In addition, this object supports the <b>purchase()</b> method:</p> <h3>$boolean = $offering-&gt;purchase($count)</h3>
<p>Purchases the offering and returns true on success. The optional $count argument specifies the number of reserved instances to purchase (default 1).</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the reservedInstancesOfferingId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
