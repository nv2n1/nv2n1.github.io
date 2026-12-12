---

title: "euca-create-route(1)"
name: "euca-create-route"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-create-route/"
description: "euca-create-route – Add a route to a VPC route table"
---

<p> euca-create-route &#8211; Add a route to a VPC route table</p>
<h2>SYNOPSIS</h2>
<p> euca-create-route <code>-r</code> CIDR</p>
<dl>
<dt>(<code>-g</code> GATEWAY | <code>-i</code> INSTANCE | <code>-n</code> NETWORKINTERFACEID | <code>-p</code> PEERCON)</dt>
<dd> [&#8211;show-empty-fields] [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h] RTABLE</dd></dl>
<h2>DESCRIPTION</h2>
<p> Add a route to a VPC route table</p>
<h3>positional arguments:</h3>
<dl>
<dt>RTABLE</dt>
<dd> ID of the route table to add the route to (required)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>-r</code> CIDR, <code>--cidr</code> CIDR</dt>
<dd> CIDR address block the route should affect (required)</dd>
<dt><code>-g</code> GATEWAY, <code>--gateway-id</code> GATEWAY</dt>
<dd> ID of an Internet, NAT, or virtual private gateway to target</dd>
<dt><code>-i</code> INSTANCE, <code>--instance</code> INSTANCE</dt>
<dd> ID of a NAT instance to target</dd>
<dt><code>-n</code> NETWORKINTERFACEID, <code>--network-interface</code> NETWORKINTERFACEID</dt>
<dd> ID of a network interface to target</dd>
<dt><code>-p</code> PEERCON, <code>--vpc-peering-connection</code> PEERCON</dt>
<dd> ID of a VPC peering connection to target</dd>
<dt><code>--show-empty-fields</code></dt>
<dd> show empty values as &quot;(nil)&quot;</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> compute service endpoint URL</dd>
<dt><code>--region</code> USER [at] REGION</dt>
<dd> region and/or user names to search when looking up config file data</dd>
<dt> <code>-I</code> KEY_ID, <code>--access-key-id</code> KEY_ID</dt>
<dt> <code>-S</code> KEY, <code>--secret-key</code> KEY</dt>
<dt> <code>--security-token</code> TOKEN</dt>
<dt><code>--debug</code></dt>
<dd>show debugging output</dd>
<dt><code>--debugger</code></dt>
<dd> launch interactive debugger on error</dd>
<dt><code>--version</code></dt>
<dd> show the program&#8217;s version and exit</dd>
<dt><code>-h</code>, <code>--help</code></dt>
<dd> show this help message and exit </dd>
</dl>
