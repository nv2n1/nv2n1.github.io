---
title: "VM::EC2::Spot::PriceHistory(3)"
name: "vm-ec2-spot-pricehistory"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-spot-pricehistory/"
description: "VM::EC2::Spot::PriceHistory – Object describing an Amazon EC2 spot instance price history record"
---

<p>VM::EC2::Spot::PriceHistory – Object describing an Amazon EC2 spot instance price history record</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  my @history = $ec2-&gt;describe_spot_price_history(-start_time =&gt; '2011-09-01T00:00:00',
                                                  -end_time   =&gt; '2011-09-05T00:00:00',
                                                  -availability_zone =&gt; 'us-east-1a',
                                                  -instance_type   =&gt; 'm1.small',
                                                  -filter     =&gt; {'product-description'=&gt;'*Linux*'},
                                                } or die $ec2-&gt;error_str;
  for my $h (@history) {
    print join("\t",$h-&gt;timestamp,
                    $h-&gt;spot_price,
                    $h-&gt;instanceType,
                    $h-&gt;productDescription,
                    $h-&gt;availability_zone),"\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 spot instance price history record, and is returned by VM::EC2-&gt;<b>describe_spot_price_history()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> instanceType         -- Instance type, e.g. 'm1.small'
 productDescription   -- Product description, e.g. &quot;windows&quot;
 spotPrice            -- Price, in dollars per run-hour.
 timestamp            -- Timestamp of data point, in format yyyy-mm-ddThh:mm:ss.000Z
 availabilityZone     -- Availability zone of spot instance.
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
