---

title: "euare-roleaddpolicy(1)"
name: "euare-roleaddpolicy"
section: "1"
letter: "e"
url: "/docs/linux/man/1-euare-roleaddpolicy/"
description: "euare-roleaddpolicy – Add a new policy to a role. To add more complex policies than this tool supports, see euare-roleuploadpolicy(1)."
---

<p> euare-roleaddpolicy &#8211; Add a new policy to a role. To add more complex policies than this tool supports, see <a href="/docs/linux/man/1-euare-roleuploadpolicy/">euare-roleuploadpolicy</a>(1).</p>
<h2>SYNOPSIS</h2>
<p> euare-roleaddpolicy <code>-p</code> POLICY <code>-e</code> {Allow,Deny} <code>-a</code> ACTIONS <code>-c</code> RESOURCES</p>
<dl>
<dt>[-o] [&#8211;as-account ACCOUNT] [-U URL]</dt>
<dd> [&#8211;region USER [at] REGION] [-I KEY_ID] [-S KEY] [&#8211;security-token TOKEN] [&#8211;debug] [&#8211;debugger] [&#8211;version] [-h] ROLE</dd></dl>
<h2>DESCRIPTION</h2>
<p> Add a new policy to a role. To add more complex policies than this tool supports, see <a href="/docs/linux/man/1-euare-roleuploadpolicy/">euare-roleuploadpolicy</a>(1).</p>
<h3>positional arguments:</h3>
<dl>
<dt>ROLE</dt>
<dd> role to attach the policy to (required)</dd></dl>
<h3>optional arguments:</h3>
<dl>
<dt><code>-p</code> POLICY, <code>--policy-name</code> POLICY</dt>
<dd> name of the new policy (required)</dd>
<dt><code>-e</code> {Allow,Deny}, <code>--effect</code> {Allow,Deny}</dt>
<dd> whether the new policy should Allow or Deny (required)</dd>
<dt><code>-a</code> ACTIONS, <code>--action</code> ACTIONS</dt>
<dd> action(s) the policy should apply to (at least one required)</dd>
<dt><code>-c</code> RESOURCES, <code>--resource</code> RESOURCES</dt>
<dd> resource(s) the policy should apply to (at least one required)</dd>
<dt><code>-o</code>, <code>--output</code></dt>
<dd> also display the newly-created policy</dd>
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
