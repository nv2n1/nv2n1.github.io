---
title: "VM::EC2::VPC::VpnTunnelTelemetry(3)"
name: "vm-ec2-vpc-vpntunneltelemetry"
section: "3"
letter: "v"
url: "/docs/linux/man/3-vm-ec2-vpc-vpntunneltelemetry/"
description: "VM::EC2::VPC::TunnelTelemetry – Virtual Private Cloud VPN tunnel telemetry"
---

<p>VM::EC2::VPC::TunnelTelemetry – Virtual Private Cloud VPN tunnel telemetry</p> <h2>SYNOPSIS</h2>
<pre><code> use VM::EC2;
 my $ec2       = VM::EC2-&gt;new(...);
 my $vpn       = $ec2-&gt;describe_vpn_connections(-vpn_connection_id=&gt;'vpn-12345678');
 my $telemetry = $vpn-&gt;vpn_telemetry;
 print $telemetry-&gt;status,"\n";</code></pre><h2>DESCRIPTION</h2>
<p>This object represents an Amazon EC2 VPC route, and is returned by VM::EC2-&gt;<b>describe_vpn_connections()</b></p> <h2>METHODS</h2>
<p>These object methods are supported:</p>

<pre> outsideIpAddress             -- The Internet-routable IP address of the virtual
                                 private gateway's outside interface.
 status                       -- The status of the VPN tunnel.
                                 Valid values: UP | DOWN
 lastStatusChange             -- The date and time of the last change in status.
 statusMessage                -- If an error occurs, a description of the error.
 acceptedRouteCount           -- The number of accepted routes.
</pre>
<p>The object also supports the <b>tags()</b> method described in VM::EC2::Generic:</p> <h2>STRING OVERLOADING</h2>
<p>When used in a string context, this object will interpolate the status.</p> <h2>SEE ALSO</h2>
<p>VM::EC2 VM::EC2::Generic VM::EC2::Tag VM::EC2::VPC VM::EC2::VPC::VpnConnection</p> <h2>AUTHOR</h2>
<p>Lance Kinley &lt;lkinley@loyaltymethods.com&gt;.</p>
<p>Copyright (c) 2012 Loyalty Methods, Inc.</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p>
