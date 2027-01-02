---
title: "VM::EC2::Instance::MonitoringState(3)"
name: "vm-ec2-instance-monitoringstate"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-instance-monitoringstate/"
description: "VM::EC2::MonitoringState – Object describing the monitoring state of an EC2 instance"
---

<p>VM::EC2::MonitoringState – Object describing the monitoring state of an EC2 instance</p> <h2>SYNOPSIS</h2>
<pre><code>  use VM::EC2;
  $ec2        = VM::EC2-&gt;new(...);
  $monitor    = $ec2-&gt;monitor_instances('i-12345');
  $instance   = $monitor-&gt;instanceId;
  $monitoring = $monitor-&gt;monitoring;
  $monitor-&gt;enable;
  $monitor-&gt;disable;</code></pre><h2>DESCRIPTION</h2>
<p>This object represents the monitoring state of an Amazon EC2 instance.</p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> instanceId       -- The instance that is being reported
 monitoring       -- The monitoring state: one of &quot;disabled&quot;, &quot;enabled&quot;, &quot;pending&quot;
</pre>
<p>To turn monitoring of an instance on, call:</p>

<pre> $monitor-&gt;enable();
</pre>
<p>to unmonitor an instance, call:</p>

<pre> $monitor&gt;disable();
</pre>
<p>It is probably easier to control this using the Instance object's <b>monitoring()</b> method.</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the string &quot;$instanceId monitoring is $monitoring&quot;.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Instance</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
