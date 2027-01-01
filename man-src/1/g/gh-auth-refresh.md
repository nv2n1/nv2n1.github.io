---
title: "gh-auth-refresh(1)"
name: "gh-auth-refresh"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-auth-refresh/"
description: "gh-auth-refresh – Refresh stored authentication credentials"
---

<p>gh-auth-refresh – Refresh stored authentication credentials</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh auth refresh [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Expand or fix the permission scopes for stored credentials for active account.</p>

<p>The <b>--scopes</b> flag accepts a comma separated list of scopes you want your gh credentials to have. If no scopes are provided, the command maintains previously added scopes.</p>

<p>The <b>--remove-scopes</b> flag accepts a comma separated list of scopes you want to remove from your gh credentials. Scope removal is idempotent. The minimum set of scopes (<b>repo</b>, <b>read:org</b>, and <b>gist</b>) cannot be removed.</p>

<p>The <b>--reset-scopes</b> flag resets the scopes for your gh credentials to the default set of scopes for your auth flow.</p>

<p>If you have multiple accounts in <b>gh auth status</b> and want to refresh the credentials for an inactive account, you will have to use <b>gh auth switch</b> to that account first before using this command, and then switch back when you are done.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The GitHub host to use for authentication  </dd> 
<dt><b>--insecure-storage</b></dt> 
<dd>Save authentication credentials in plain text instead of credential store  </dd> 
<dt><b>-r</b>, <b>--remove-scopes</b> <b>&lt;strings&gt;</b></dt> 
<dd>Authentication scopes to remove from gh  </dd> 
<dt><b>--reset-scopes</b></dt> 
<dd>Reset authentication scopes to the default minimum set of scopes  </dd> 
<dt><b>-s</b>, <b>--scopes</b> <b>&lt;strings&gt;</b></dt> 
<dd>Additional authentication scopes for gh to have   </dd>
</dl> <h2>EXAMPLE</h2>
<pre>$ gh auth refresh --scopes write:org,read:public_key
# =&gt; open a browser to add write:org and read:public_key scopes
$ gh auth refresh
# =&gt; open a browser to ensure your authentication credentials have the correct minimum scopes
$ gh auth refresh --remove-scopes delete_repo
# =&gt; open a browser to idempotently remove the delete_repo scope
$ gh auth refresh --reset-scopes
# =&gt; open a browser to re-authenticate with the default minimum scopes
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-auth(1)</b></p>
