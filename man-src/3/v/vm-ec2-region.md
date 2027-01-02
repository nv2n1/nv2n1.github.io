---
title: "VM::EC2::Region(3)"
name: "vm-ec2-region"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-region/"
description: "VM::EC2::Region – Object describing an Amazon region"
---

<p>VM::EC2::Region – Object describing an Amazon region</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2       = VM::EC2-&gt;new(...);
  @regions   = $ec2-&gt;describe_regions();
  $region  = $regions[0];
  $name    = $region-&gt;regionName;
  $url     = $region-&gt;regionEndpoint;
  @zones   = $region-&gt;zones;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 region, and is returned by VM::EC2-&gt;<b>describe_regions()</b>.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> regionName      -- Name of the region, e.g. &quot;eu-west-1&quot;
 regionEndpoint  -- URL endpoint for AWS API calls, e.g. 
                    &quot;ec2.eu-west-1.amazonaws.com&quot;
 zones           -- List of availability zones within this
                    region, as VM::EC2::AvailabilityZone
                    objects.
</pre>
<p>Note that you should prefix the endpoint with http:// or https:// before using it to change the VM::EC2 endpoint with the <b>endpoint()</b> call. If you do not do so, then https:// will be assumed.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the regionName.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
