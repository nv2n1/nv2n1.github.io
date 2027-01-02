---
title: "VM::EC2::Volume::StatusItem(3)"
name: "vm-ec2-volume-statusitem"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-volume-statusitem/"
description: "VM::EC2::Volume::StatusItem – Object describing a volume status event"
---

<p>VM::EC2::Volume::StatusItem – Object describing a volume status event</p> <h2>SYNOPSIS</h2>
<pre><code> @status_items = $ec2-&gt;describe_volume_status();
 for my $i (@status_items) {
    print $i-&gt;volume_id,': ',$i-&gt;status,"\n";
    if (my $e = $i-&gt;events) {
       print $i-&gt;volume_id,' event = ',$e;
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an volume status returned by $ec2-&gt;<b>describe_volume_status()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> volumeId             -- The ID of the affected volume.
 volume               -- The VM::EC2::Volume object corresponding to the volume_id.
 availability_zone    -- The availability zone of this volume.
 volumeStatus         -- A VM::EC2::Volume::Status object indicating the status of the volume.
 status               -- Shorter version of the above.
 actionsSet           -- The list of actions that you might wish to take
                            in response to this status, represented as
                            VM::EC2::Volume::Status::Action objects.
 actions              -- Shorter version of the above.
 eventsSet            -- A list of VM::EC2::Volume::Status::Event objects
                           which provide information about the nature and time
                           of the event.
 events               -- Shorter version of the above.
</pre>
<p>NOTE: There are a number of inconsistencies in the AWS documentation for this data type. The event and action fields are described as being named eventSet and actionSet, but the XML example and practical experience show the fields being named eventsSet and actionsSet. The volumeStatus is documented as being a list, but practice shows that it is a single value only.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
