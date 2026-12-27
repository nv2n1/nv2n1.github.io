---
title: "podman-network-inspect(1)"
name: "podman-network-inspect"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-inspect/"
description: "podman-network-inspect – Display the network configuration for one or more networks"
---

<p>podman-network-inspect – Display the network configuration for one or more networks</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network inspect [options] network [network ...]</code></pre><h2>DESCRIPTION</h2>
<p>Display the (JSON format) network configuration.</p>
 <h2>OPTIONS</h2> <h3><b>--format</b>, <b>-f</b>=<i>format</i></h3>
<p>Pretty-print networks to JSON or using a Go template.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Containers ...</td> <td>Running containers on this network.</td> </tr> <tr> <td>.Created ...</td> <td>Timestamp when the network was created</td> </tr> <tr> <td>.DNSEnabled</td> <td>Network has dns enabled (boolean)</td> </tr> <tr> <td>.Driver</td> <td>Network driver</td> </tr> <tr> <td>.ID</td> <td>Network ID</td> </tr> <tr> <td>.Internal</td> <td>Network is internal (boolean)</td> </tr> <tr> <td>.IPAMOptions ...</td> <td>Network ipam options</td> </tr> <tr> <td>.IPv6Enabled</td> <td>Network has ipv6 subnet (boolean)</td> </tr> <tr> <td>.Labels ...</td> <td>Network labels</td> </tr> <tr> <td>.Name</td> <td>Network name</td> </tr> <tr> <td>.Network ...</td> <td>Nested Network type</td> </tr> <tr> <td>.NetworkDNSServers</td> <td>Array of DNS servers used in this network</td> </tr> <tr> <td>.NetworkInterface</td> <td>Name of the network interface on the host</td> </tr> <tr> <td>.Options ...</td> <td>Network options</td> </tr> <tr> <td>.Routes</td> <td>List of static routes for this network</td> </tr> <tr> <td>.Subnets</td> <td>List of subnets on this network</td> </tr>
</table>
 <h2>EXAMPLE</h2>
<p>Inspect the default podman network.</p>

<pre>$ podman network inspect podman
[
    {
        &quot;name&quot;: &quot;podman&quot;,
        &quot;id&quot;: &quot;2f259bab93aaaaa2542ba43ef33eb990d0999ee1b9924b557b7be53c0b7a1bb9&quot;,
        &quot;driver&quot;: &quot;bridge&quot;,
        &quot;network_interface&quot;: &quot;podman0&quot;,
        &quot;created&quot;: &quot;2021-06-03T12:04:33.088567413+02:00&quot;,
        &quot;subnets&quot;: [
            {
                &quot;subnet&quot;: &quot;10.88.0.0/16&quot;,
                &quot;gateway&quot;: &quot;10.88.0.1&quot;
            }
        ],
        &quot;ipv6_enabled&quot;: false,
        &quot;internal&quot;: false,
        &quot;dns_enabled&quot;: false,
        &quot;ipam_options&quot;: {
            &quot;driver&quot;: &quot;host-local&quot;
        }
    }
]
</pre>

<p>Show the subnet and gateway for a network.</p>

<pre>$ podman network inspect podman --format &quot;{{range .Subnets}}Subnet: {{.Subnet}} Gateway: {{.Gateway}}{{end}}&quot;
Subnet: 10.88.0.0/16 Gateway: 10.88.0.1
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b>, <b>podman-network-ls(1)</b>, <b>podman-network-create(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2021, Updated with the new network format by Paul Holzinger pholzing@redhat.com ⟨mailto:pholzing@redhat.com⟩</p>

<p>August 2019, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
