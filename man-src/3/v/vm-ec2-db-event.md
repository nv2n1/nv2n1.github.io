---
title: "VM::EC2::DB::Event(3)"
name: "vm-ec2-db-event"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-db-event/"
description: "VM::EC2::DB::Event – An RDS Database Event"
---

<p>VM::EC2::DB::Event – An RDS Database Event</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 $ec2 = VM::EC2-&gt;new(...);
 my @events = $ec2-&gt;describe_events;
 print $_,"\n" foreach grep { $_-&gt;SourceIdentifier eq 'mydbinstance' } @events;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an event related to DB instances, DB security groups, DB snapshots, and DB parameter groups that have happened in the past 14 days.</p> <h2>STRING OVERLOADING</h2>
<p>In string context, this object returns a string with the date, identifier of the source of the event, and the event message.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::DB::Instance</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2013 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
