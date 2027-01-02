---
title: "VM::EC2::ReservedInstance::Listing(3)"
name: "vm-ec2-reservedinstance-listing"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance-listing/"
description: "VM::EC2::ReservedInstance::Listing – Object describing an Amazon EC2 reserved instance listing"
---

<p>VM::EC2::ReservedInstance::Listing – Object describing an Amazon EC2 reserved instance listing</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @listings = $ec2-&gt;describe_reserved_instances_listings();
  for my $l (@listings) {
    print $l-&gt;reservedInstancesId,"\n";
    print $l-&gt;createDate,"\n";
    print $l-&gt;status,"\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance listing, as returned by VM::EC2-&gt;<b>describe_reserved_instances_listings()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> reservedInstancesListingId  -- ID of this listing
 reservedInstancesId         -- The ID of the Reserved Instance
 
 createDate                  -- The time the listing was created
 updateDate                  -- The last modified timestamp of the listing
 status                      -- The status of the Reserved Instance listing
                                Valid values:
                                 active | pending | cancelled | closed
 statusMessage               -- The reason for the current status of the listing
                                The response can be blank.
 instanceCounts              -- Number of instances in this state
 priceSchedules              -- Price of the Reserved Instance listing
 clientToken                 -- The idempotency token you provided when you
                                created the listing
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the reservedInstancesListingId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
