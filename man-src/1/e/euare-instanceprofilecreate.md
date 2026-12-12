---

title: "euare-instanceprofilecreate(1)"
name: "euare-instanceprofilecreate"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euare-instanceprofilecreate/"
description: "euare-instanceprofilecreate – Create a new instance profile"
---

<p> euare-instanceprofilecreate &#8211; Create a new instance profile</p>
<h2>SYNOPSIS</h2>
<p> euare-instanceprofilecreate [-p PATH] [-r ROLE | <code>--create-role]</code> [-v]</p>
<dl>
<dt>[&#8211;as-account ACCOUNT] [-U URL]</dt>
<dd> [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h] IPROFILE</dd></dl>
<h2>DESCRIPTION</h2>
<p> Create a new instance profile</p>
<h3>positional arguments:</h3>
<dl>
<dt>IPROFILE</dt>
<dd> name of the new instance profile (required)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>-p</code> PATH, <code>--path</code> PATH</dt>
<dd> path for the new instance profile (default: &quot;/&quot;)</dd>
<dt><code>-r</code> ROLE, <code>--add-role</code> ROLE</dt>
<dd> also add a role to the new instance profile</dd>
<dt><code>--create-role</code></dt>
<dd> also create a role with the same name and path and add it to the instance profile</dd>
<dt><code>-v</code>, <code>--verbose</code></dt>
<dd> print the new instance profile&#8217;s ARN and GUID</dd>
<dt><code>--as-account</code> ACCOUNT</dt>
<dd> [Eucalyptus cloud admin only] run this command as the administrator of another account</dd>
<dt><code>-U</code> URL, <code>--url</code> URL</dt>
<dd> identity service endpoint URL</dd>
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
