---
title: "VM::EC2::REST::private_ip(3)"
name: "vm-ec2-rest-private_ip"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-rest-private_ip/"
description: "VM::EC2::REST::private_ip"
---

<h2>NAME VM::EC2::REST::private_ip - Control private IP addresses associated with instances</h2> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2 ':vpc';</code></pre><h2>METHODS</h2>
<p>These methods allow you to control private IP addresses associated with instances running in a VPC.</p> <h3>$result = $ec2-&gt;assign_private_ip_addresses(%args)</h3>
<p>Assign one or more secondary private IP addresses to a network interface. You can either set the addresses explicitly, or provide a count of secondary addresses, and let Amazon select them for you.</p>
<p>Required arguments:</p>

<pre> -network_interface_id    The network interface to which the IP address(es)
                          will be assigned.
 -private_ip_address      One or more secondary IP addresses, as a scalar string
 -private_ip_addresses    or array reference. (The two arguments are equivalent).
</pre>
<p>Optional arguments:</p>

<pre> -allow_reassignment      If true, allow assignment of an IP address is already in
                          use by another network interface or instance.
</pre>
<p>The following are valid arguments to -private_ip_address:</p>

<pre> -private_ip_address =&gt; '192.168.0.12'                    # single address
 -private_ip_address =&gt; ['192.168.0.12','192.168.0.13]    # multiple addresses
 -private_ip_address =&gt; 3                                 # autoselect three addresses
</pre>
<p>The mixed form of address, such as ['192.168.0.12','auto'] is not allowed in this call.</p>
<p>On success, this method returns true.</p> <h3>$result = $ec2-&gt;unassign_private_ip_addresses(%args)</h3>
<p>Unassign one or more secondary private IP addresses from a network interface.</p>
<p>Required arguments:</p>

<pre> -network_interface_id    The network interface to which the IP address(es)
                          will be assigned.
 -private_ip_address      One or more secondary IP addresses, as a scalar string
 -private_ip_addresses    or array reference. (The two arguments are equivalent).
</pre>
<p>The following are valid arguments to -private_ip_address:</p>

<pre> -private_ip_address =&gt; '192.168.0.12'                    # single address
 -private_ip_address =&gt; ['192.168.0.12','192.168.0.13]    # multiple addresses
</pre>
<p>On success, this method returns true.</p> <h2>SEE ALSO</h2>
<p>VM::EC2</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2011 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
