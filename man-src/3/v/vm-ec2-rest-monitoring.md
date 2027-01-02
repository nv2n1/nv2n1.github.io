---
title: "VM::EC2::REST::monitoring(3)"
name: "vm-ec2-rest-monitoring"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-monitoring/"
description: "VM::EC2::REST::monitoring"
---

<pre><code> use VM::EC2 ':misc';</code></pre><h2>METHODS</h2>
<p>These methods enable the monitoring/unmonitoring of instances.</p> <h3>@monitoring_state = $ec2-&gt;monitor_instances(@list_of_instanceIds)</h3> <h3>@monitoring_state = $ec2-&gt;monitor_instances(-instance_id=&gt;\@instanceIds)</h3>
<p>This method enables monitoring for the listed instances and returns a list of VM::EC2::Instance::MonitoringState objects. You can later use these objects to activate and inactivate monitoring.</p> <h3>@monitoring_state = $ec2-&gt;unmonitor_instances(@list_of_instanceIds)</h3> <h3>@monitoring_state = $ec2-&gt;unmonitor_instances(-instance_id=&gt;\@instanceIds)</h3>
<p>This method disables monitoring for the listed instances and returns a list of VM::EC2::Instance::MonitoringState objects. You can later use these objects to activate and inactivate monitoring.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
