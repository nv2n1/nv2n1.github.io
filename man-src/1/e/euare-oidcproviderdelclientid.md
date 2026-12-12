---

title: "euare-oidcproviderdelclientid(1)"
name: "euare-oidcproviderdelclientid"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euare-oidcproviderdelclientid/"
description: "euare-oidcproviderdelclientid – Remove a client ID from an OpenID Connect provider"
---

<p> euare-oidcproviderdelclientid &#8211; Remove a client ID from an OpenID Connect provider</p>
<h2>SYNOPSIS</h2>
<p> euare-oidcproviderdelclientid <code>-c</code> CLIENT [&#8211;as-account ACCOUNT] [-U URL]</p>
<dl>
<dt>[&#8211;region USER [at] REGION] [-I KEY_ID]</dt>
<dd> [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h] OIDC</dd></dl>
<h2>DESCRIPTION</h2>
<p> Remove a client ID from an OpenID Connect provider</p>
<h3>positional arguments:</h3>
<dl>
<dt>OIDC</dt>
<dd> the ARN of the provider to update (required)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>-c</code> CLIENT, <code>--client-id</code> CLIENT</dt>
<dd> the client ID to remove from the provider (required)</dd>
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
