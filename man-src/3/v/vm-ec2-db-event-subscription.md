---
title: "VM::EC2::DB::Event::Subscription(3)"
name: "vm-ec2-db-event-subscription"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-event-subscription/"
description: "VM::EC2::DB::Event::Subscription – An RDS Database Event Subscription"
---

<p>VM::EC2::DB::Event::Subscription – An RDS Database Event Subscription</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2     = VM::EC2-&gt;new(...);
  @subs = $ec2-&gt;describe_event_subscriptions;
  @db_subs = grep { $_-&gt;SourceType eq 'db-instance' } @subs;
  @enabled = grep { $_-&gt;Enabled } @subs;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an RDS Event Subscription. It is the resultant output of a VM::EC2-&gt;<b>describe_event_subscriptions()</b> and VM::EC2-&gt;<b>create_event_subscription()</b> call.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will output the CustSubscriptionId.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
