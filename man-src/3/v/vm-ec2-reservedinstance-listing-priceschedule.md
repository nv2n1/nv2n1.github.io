---
title: "VM::EC2::ReservedInstance::Listing::PriceSchedule(3)"
name: "vm-ec2-reservedinstance-listing-priceschedule"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-reservedinstance-listing-priceschedule/"
description: "VM::EC2::ReservedInstance::Listing::PriceSchedule – Object describing an Amazon EC2 reserved instance listing price schedule"
---

<p>VM::EC2::ReservedInstance::Listing::PriceSchedule – Object describing an Amazon EC2 reserved instance listing price schedule</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @listings = $ec2-&gt;describe_reserved_instances_listings();
  for my $l (@listings) {
    foreach ($l-&gt;priceSchedules) {
      print $_,"\n";
    }
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 reserved instance listing price schedule (PriceScheduleSetItemType)</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> term           -- The number of months remaining in the reservation
 price          -- The fixed price for the term
 currencyCode   -- The currency for transacting the Reserved Instance resale.
                   At this time, the only supported currency is USD
 active         -- The current price schedule, as determined by the term
                   remaining for the Reserved Instance in the listing
</pre> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the reservedInstancesListingId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&lt;gt&gt;.</p>
<p>Copyright (c) 2014 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
