---
title: "podman-network-ls(1)"
name: "podman-network-ls"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-network-ls/"
description: "podman-network-ls – Display a summary of networks"
---

<p>podman-network-ls – Display a summary of networks</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman network ls [options]</code></pre><h2>DESCRIPTION</h2>
<p>Displays a list of existing podman networks.</p>
 <h2>OPTIONS</h2> <h3><b>--filter</b>, <b>-f</b>=<i>filter=value</i></h3>
<p>Provide filter values.</p>

<p>The <i>filters</i> argument format is of <b>key=value</b>. If there is more than one <i>filter</i>, then pass multiple OPTIONS: <b>--filter</b> <i>foo=bar</i> <b>--filter</b> <i>bif=baz</i>.</p>

<p>Supported filters:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Filter</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>driver</td> <td>Filter by driver type.</td> </tr> <tr> <td>id</td> <td>Filter by full or partial network ID.</td> </tr> <tr> <td>label</td> <td>Filter by network with (or without, in the case of label!=[...] is used) the specified labels.</td> </tr> <tr> <td>name</td> <td>Filter by network name (accepts <b>regex</b>).</td> </tr> <tr> <td>until</td> <td>Filter by networks created before given timestamp.</td> </tr> <tr> <td>dangling</td> <td>Filter by networks with no containers attached.</td> </tr>
</table>

<p>The <b>driver</b> filter accepts values: <b>bridge</b>, <b>macvlan</b>, <b>ipvlan</b>.</p>

<p>The <b>label</b> <i>filter</i> accepts two formats. One is the <b>label</b>=<i>key</i> or <b>label</b>=<i>key</i>=<i>value</i>, which shows networks with the specified labels. The other format is the <b>label!</b>=<i>key</i> or <b>label!</b>=<i>key</i>=<i>value</i>, which shows networks without the specified labels.</p>

<p>The <b>until</b> <i>filter</i> can be Unix timestamps, date formatted timestamps, or Go duration strings (e.g. 10m, 1h30m) computed relative to the machine's time.</p>

<p>The <b>dangling</b> <i>filter</i> accepts values <b>true</b> or <b>false</b>.</p>
 <h3><b>--format</b>=<i>format</i></h3>
<p>Change the default output format. This can be of a supported type like 'json' or a Go template. Valid placeholders for the Go template are listed below:</p>

<table border="1" style="border-style: solid;"> <tr> <td><b></b><b>Placeholder</b><b></b><b></b></td> <td><b></b><b>Description</b><b></b><b></b></td> </tr> <tr> <td>.Created ...</td> <td>Timestamp when the network was created</td> </tr> <tr> <td>.DNSEnabled</td> <td>Network has dns enabled (boolean)</td> </tr> <tr> <td>.Driver</td> <td>Network driver</td> </tr> <tr> <td>.ID</td> <td>Network ID</td> </tr> <tr> <td>.Internal</td> <td>Network is internal (boolean)</td> </tr> <tr> <td>.IPAMOptions ...</td> <td>Network ipam options</td> </tr> <tr> <td>.IPv6Enabled</td> <td>Network has ipv6 subnet (boolean)</td> </tr> <tr> <td>.Labels</td> <td>Network labels</td> </tr> <tr> <td>.Name</td> <td>Network name</td> </tr> <tr> <td>.NetworkDNSServers</td> <td>Array of DNS servers used in this network</td> </tr> <tr> <td>.NetworkInterface</td> <td>Name of the network interface on the host</td> </tr> <tr> <td>.Options ...</td> <td>Network options</td> </tr> <tr> <td>.Routes</td> <td>List of static routes for this network</td> </tr> <tr> <td>.Subnets</td> <td>List of subnets on this network</td> </tr>
</table>
 <h3><b>--no-trunc</b></h3>
<p>Do not truncate the network ID.</p>
 <h3><b>--noheading</b>, <b>-n</b></h3>
<p>Omit the table headings from the listing.</p>
 <h3><b>--quiet</b>, <b>-q</b></h3>
<p>The <b>quiet</b> option restricts the output to only the network names.</p>
 <h2>EXAMPLE</h2>
<p>Display networks:</p>

<pre>$ podman network ls
NETWORK ID    NAME         DRIVER
88a7120ee19d  podman       bridge
6dd508dbf8cd  podman6  bridge
8e35c2cd3bf6  podman5  macvlan
</pre>

<p>Display only network names:</p>

<pre>$ podman network ls -q
podman
podman2
outside
podman9
</pre>

<p>Display name of network which support bridge plugin:</p>

<pre>$ podman network ls --filter driver=bridge --format {{.Name}}
podman
podman2
podman9
</pre>

<p>List networks with their subnets:</p>

<pre>$ podman network ls --format &quot;{{.Name}}: {{range .Subnets}}{{.Subnet}} {{end}}&quot;
podman: 10.88.0.0/16
podman3: 10.89.30.0/24 fde4:f86f:4aab:e68f::/64
macvlan:
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-network(1)</b>, <b>podman-network-inspect(1)</b>, <b>podman-network-create(1)</b></p>
 <h2>HISTORY</h2>
<p>August 2021, Updated with the new network format by Paul Holzinger pholzing@redhat.com ⟨mailto:pholzing@redhat.com⟩</p>

<p>August 2019, Originally compiled by Brent Baude bbaude@redhat.com ⟨mailto:bbaude@redhat.com⟩</p>
