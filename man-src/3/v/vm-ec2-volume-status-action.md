---
title: "VM::EC2::Volume::Status::Action(3)"
name: "vm-ec2-volume-status-action"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-volume-status-action/"
description: "VM::EC2::Volume::Status::Action – Object describing a scheduled volume maintenance event"
---

<p>VM::EC2::Volume::Status::Action – Object describing a scheduled volume maintenance event</p> <h2>SYNOPSIS</h2>
<pre><code> @status_items = $ec2-&gt;describe_volume_status();
 for my $i (@status_items) {
    for my $event ($i-&gt;events) {
       print $i-&gt;volume_id,': ',
             $event-&gt;code,' ',
             $event-&gt;type, ' ',
             $event-&gt;description,"\n";
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This objects reflects the actions you may have to take in response to a volume event, as described at:</p>
<p>http://docs.amazonwebservices.com/AWSEC2/latest/APIReference/ApiReference-query-DescribeVolumeStatus.html</p> <h2>METHODS</h2>
<pre> code            -- The code identifying the action.
 eventType       -- The ID of the action.
 description     -- A description of the action.
 type            -- Alias for eventType
 
 id              -- Alias for eventId
</pre>
<p>When used in a string context, this object interpolates as a string using the action code.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Volume VM::EC2::Volume::Status VM::EC2::Volume::StatusItem VM::EC2::Volume::Status::Details VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
