---
title: "VM::EC2::Instance::Status::Details(3)"
name: "vm-ec2-instance-status-details"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-status-details/"
description: "VM::EC2::Instance::Status::Details – Object describing the details of an instance status check"
---

<p>VM::EC2::Instance::Status::Details – Object describing the details of an instance status check</p> <h2>SYNOPSIS</h2>
<pre><code> @status_items = $ec2-&gt;describe_instance_status();
 for my $i (@status_items) {
    print $i-&gt;instance_id,
           ': instance check=',$i-&gt;instance_status,
           ', system check=',$i-&gt;system_status,"\n";
   if ($i-&gt;instance_status ne 'ok') {
      my @details = $i-&gt;instance_status-&gt;details;
      for my $d (@details) {
            print $d-&gt;name,"\n";
            print $d-&gt;status,"\n";
            print $d-&gt;impaired_since,"\n";
      }
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents additional details about a failed system or instance status check.</p> <h2>METHODS</h2>
<p>These methods are supported:</p>

<pre> name()           -- The type of instance status detail, such as &quot;reachability&quot;.
 status()         -- The status of the check, &quot;passed&quot;, &quot;failed&quot; or &quot;insufficient-data&quot;.
 impaired_since() -- The time when a status check failed as a DateTime string.
</pre>
<p>In a string context, this object interpolates as the <b>name()</b>.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance VM::EC2::Instance::State VM::EC2::Instance::StatusItem VM::EC2::Instance::Status VM::EC2::Instance::Status::Event VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
