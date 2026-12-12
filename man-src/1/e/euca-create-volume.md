---

title: "euca-create-volume(1)"
name: "euca-create-volume"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euca-create-volume/"
description: "euca-create-volume – Create a new volume"
---

<p> euca-create-volume &#8211; Create a new volume</p>
<h2>SYNOPSIS</h2>
<p> euca-create-volume <code>-z</code> ZONE [-s GiB] [&#8211;snapshot SNAPSHOT] [-t VOLTYPE]</p>
<dl>
<dt>[-i IOPS] [&#8211;show-empty-fields] [-U URL]</dt>
<dd> [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h]</dd></dl>
<h2>DESCRIPTION</h2>
<p> Create a new volume</p>
<h3>optional arguments:</h3>
<dl>
<dt><code>-z</code> ZONE, <code>--availability-zone</code> ZONE</dt>
<dd> availability zone in which to create the new volume (required)</dd>
<dt><code>-s</code> GiB, <code>--size</code> GiB</dt>
<dd> size of the new volume in GiB (required unless <code>--snapshot</code> is used)</dd>
<dt><code>--snapshot</code> SNAPSHOT</dt>
<dd> snapshot from which to create the new volume</dd>
<dt><code>-t</code> VOLTYPE, <code>--type</code> VOLTYPE</dt>
<dd> volume type</dd>
<dt><code>-i</code> IOPS, <code>--iops</code> IOPS</dt>
<dd> number of I/O operations per second</dd>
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
