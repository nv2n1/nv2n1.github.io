---
title: "VM::EC2::REST::windows(3)"
name: "vm-ec2-rest-windows"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-windows/"
description: "VM::EC2::REST::windows"
---

<h2>NAME VM::EC2::REST::windows - Windows platform-related functions</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':misc';</code></pre><h2>METHODS</h2>
<p>These methods control several Windows platform-related functions. However, only GetPasswordData is implemented by VM::EC2 (volunteers welcome).</p>
<p>Implemented: <br/> GetPasswordData</p>
<p>Unimplemented: <br/> BundleInstance <br/> CancelBundleTask <br/> DescribeBundleTasks</p> <h3>$password_data = $ec2-&gt;get_password_data($instance_id);</h3> <h3>$password_data = $ec2-&gt;get_password_data(-instance_id=&gt;$id);</h3>
<p>For Windows instances, get the administrator's password as a VM::EC2::Instance::PasswordData object.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
