---
title: "VM::EC2::Instance::Status::Event(3)"
name: "vm-ec2-instance-status-event"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-status-event/"
description: "VM::EC2::Instance::Status::Event – Object describing a scheduled instance maintenance event"
---

<p>VM::EC2::Instance::Status::Event – Object describing a scheduled instance maintenance event</p> <h2>SYNOPSIS</h2>
<pre><code> @status_items = $ec2-&gt;describe_instance_status();
 for my $i (@status_items) {
    for my $event ($i-&gt;events) {
       print $i-&gt;instance_id,': ',
             $event-&gt;code,' ',
             $event-&gt;description, ' ',
             $event-&gt;notBefore, ' ',
             $event-&gt;notAfter,"\n";
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This objects describes a scheduled maintenance event on an instance, and is returned by calling the <b>events()</b> method of one of the status item objects returned by $ec2-&gt;<b>describe_instance_status()</b>.</p>
<p>NOTE: There is an inconsistency in the AWS documentation for this data type. The events field is documented as being a list, but the examples shown show a single object. At release time, I was unable to verify which is correct and have written the code such that it will detect a single value in the response object and return this as a single-element list.</p> <h2>METHODS</h2>
<pre> code()        -- The code for this event, one of &quot;instance-reboot&quot;, 
                    &quot;system-reboot&quot;, &quot;instance-retirement&quot;
 description() -- A description of the event.
 notBefore()   -- The earliest scheduled start time for the event.
 notAfter()    -- The latest scheduled end time for the event.
</pre>
<p>When used in a string context, this object interpolates as a string in the form:</p>

<pre> system-reboot [2011-12-05T13:00:00+0000 - 2011-12-06T13:00:00+000]
</pre> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::Instance::State VM::EC2::Instance::Status VM::EC2::Instance::StatusItem VM::EC2::Instance::Status::Details VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
