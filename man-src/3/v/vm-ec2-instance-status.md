---
title: "VM::EC2::Instance::Status(3)"
name: "vm-ec2-instance-status"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-status/"
description: "VM::EC2::Instance::Status – Object describing an instance/system status check"
---

<p>VM::EC2::Instance::Status – Object describing an instance/system status check</p> <h2>SYNOPSIS</h2>
<pre><code> @status_items = $ec2-&gt;describe_instance_status();
 for my $i (@status_items) {
    print $i-&gt;instance_id,
           ': instance check=',$i-&gt;instance_status,
           ', system check=',$i-&gt;system_status,"\n";
   if ($i-&gt;instance_status ne 'ok') {
      print $i-&gt;instance_status-&gt;details,"\n";
   }
 }</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the result of a system or instance status check operation.</p> <h2>METHODS</h2>
<p>The following methods are supported:</p>

<pre> status()              -- The status, one of &quot;ok&quot;, &quot;impaired&quot;, &quot;insufficient-data&quot;,
                            or &quot;not-applicable&quot;
 details()             -- A list of information about system instance health or
                           application instance health.
</pre>
<p>In a string context, this object interpolates with the status string.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::State VM::EC2::Instance VM::EC2::Instance::StatusItem VM::EC2::Tag</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2012 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
