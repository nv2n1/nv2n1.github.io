---

title: "euscale-set-desired-capacity(1)"
name: "euscale-set-desired-capacity"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euscale-set-desired-capacity/"
description: "euscale-set-desired-capacity – Set an auto-scaling group's desired capacity"
---

<p> euscale-set-desired-capacity &#8211; Set an auto-scaling group&#8217;s desired capacity</p>
<h2>SYNOPSIS</h2>
<p> euscale-set-desired-capacity <code>-c</code> DESIREDCAPACITY [-h] [-H] [-U URL]</p>
<dl>
<dt>[&#8211;region USER [at] REGION] [-I KEY_ID]</dt>
<dd> [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [&#8211;help] ASGROUP</dd></dl>
<h2>DESCRIPTION</h2>
<p> Set an auto-scaling group&#8217;s desired capacity</p>
<h3>positional arguments:</h3>
<dl>
<dt>ASGROUP</dt>
<dd> name of the auto-scaling group to update (required)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>-c</code> DESIREDCAPACITY, <code>--desired-capacity</code> DESIREDCAPACITY</dt>
<dd> new capacity setting for the group (required)</dd>
<dt><code>-h</code>, <code>--honor-cooldown</code></dt>
<dd> reject the request if the group is in cooldown (default: override any cooldown period)</dd>
<dt><code>-H</code>, <code>--no-honor-cooldown</code></dt>
<dd> override any cooldown period (this is the default)</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> auto-scaling service endpoint URL</dd>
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
<dt><code>--help</code></dt>
<dd> show this help message and exit </dd>
</dl>
