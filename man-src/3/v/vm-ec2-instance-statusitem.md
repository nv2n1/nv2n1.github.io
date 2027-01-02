---
title: "VM::EC2::Instance::StatusItem(3)"
name: "vm-ec2-instance-statusitem"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-statusitem/"
description: "VM::EC2::Instance::StatusItem – Object describing a instance status event"
---

<p>VM::EC2::Instance::StatusItem – Object describing a instance status event</p> <h2>SYNOPSIS</h2>
<pre><code> @status_items = $ec2-&gt;describe_instance_status();
 for my $i (@status_items) {
    print $i-&gt;instance_id,
           ': instance check=',$i-&gt;instance_status,
           ', system check=',$i-&gt;system_status,"\n";
    if (my $e = $i-&gt;events) {
       print $i-&gt;instance_id,' event = ',$e;
    }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an instance status returned by $ec2-&gt;<b>describe_instance_status()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> instanceId            -- The ID of the affected instance.
 instance              -- The VM::EC2::Instance object
 availabilityZone      -- The availability zone of this instance.
 events                -- A list of VM::EC2::Instance::Status::Event objects
                           representing a scheduled maintenance events on this
                           instance (see note).
 instanceState         -- The state of this instance (e.g. &quot;running&quot;)
 systemStatus          -- A VM::EC2::Instance::Status object indicating the
                            status of the system check.
 instanceStatus        -- A VM::EC2::Instance::Status object indicating the
                            status of the instance availability check.
</pre>
<p>NOTE: There is an inconsistency in the AWS documentation for this data type. The events field is documented as being a list, but the examples shown return a single object. At release time, I was unable to verify which is correct and have written the code such that it will always return a list, which may be single elementin length.</p>
<p>In a string context, this object will interpolate as:</p>

<pre> &quot;$instanceId: XX/2 tests passed&quot;
</pre>
<p>where XX is the number of checks that passed.</p>
<p>In the case of an instance that is not running, the interpolation will be:</p>

<pre> &quot;$instanceId: $state&quot;
</pre>
<p>Where $state is the state of the instance (e.g. &quot;stopped&quot;).</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
