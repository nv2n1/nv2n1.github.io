---
title: "VM::EC2::Spot::DatafeedSubscription(3)"
name: "vm-ec2-spot-datafeedsubscription"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-spot-datafeedsubscription/"
description: "VM::EC2::Spot::DatafeedSubscription – Object describing an Amazon EC2 spot instance datafeed subscription"
---

<p>VM::EC2::Spot::DatafeedSubscription – Object describing an Amazon EC2 spot instance datafeed subscription</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  $sub     = $ec2-&gt;create_spot_datafeed_subscription('myBucket','SPOT:');
  my $owner  = $sub-&gt;ownerId;
  my $bucket = $sub-&gt;bucket;
  my $prefix = $sub-&gt;prefix;
  my $state  = $sub-&gt;state;
  my $error  = $sub-&gt;fault;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 spot instance datafeed subscription, and is returned by VM::EC2-&gt;<b>create_spot_datafeed_subscription()</b> and VM::EC2-&gt;<b>describe_spot_datafeed_subscription()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> ownerId         -- ID of the owner of this subscription
 bucket          -- bucket receiving the subscription files
 prefix          -- prefix for log files written into the bucket
 state           -- state of the subscription; one of 'Active' or 'Inactive'
 fault           -- VM::EC2::Error object describing errors in the
                     subscription.
=head1 SEE ALSO
</pre>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
