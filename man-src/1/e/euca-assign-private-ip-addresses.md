---

title: "euca-assign-private-ip-addresses(1)"
name: "euca-assign-private-ip-addresses"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-assign-private-ip-addresses/"
description: "euca-assign-private-ip-addresses – Assign one or more private IP addresses to a network interface"
---

<p> euca-assign-private-ip-addresses &#8211; Assign one or more private IP addresses to a network interface</p>
<h2>SYNOPSIS</h2>
<p> euca-assign-private-ip-addresses [-n INTERFACE]</p>
<dl>
<dt>(<code>--secondary-address</code> ADDRESS | <code>--secondary-count</code> COUNT)</dt>
<dd> [&#8211;allow-reassignment] [&#8211;show-empty-fields] [-U URL] [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Assign one or more private IP addresses to a network interface</p>
<h2>DESCRIPTION</h2>
<p> Note that an instance&#8217;s type may affect the number of addresses it can hold at once.</p>
<h3>optional arguments:</h3>
<dl>
<dt><code>-n</code> INTERFACE, <code>--network-interface</code> INTERFACE</dt>
<dd> ID of the network interface to assign addresses to (required)</dd>
<dt><code>--secondary-address</code> ADDRESS, <code>--secondary-private-ip-address</code> ADDRESS</dt>
<dd> assign a specific secondary private IP address to the network interface. Use this option multiple times to add additional addresses.</dd>
<dt><code>--secondary-count</code> COUNT, <code>--secondary-private-ip-address-count</code> COUNT</dt>
<dd> automatically assign a specific number of secondary private IP addresses to the network interface</dd>
<dt><code>--allow-reassignment</code></dt>
<dd> Allow addresses to be assigned even if they are already associated with other interfaces</dd>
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
