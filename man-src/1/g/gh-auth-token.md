---
title: "gh-auth-token(1)"
name: "gh-auth-token"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-auth-token/"
description: "gh-auth-token – Print the authentication token gh uses for a hostname and account"
---

<p>gh-auth-token – Print the authentication token gh uses for a hostname and account</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh auth token [flags]</code></pre><h2>DESCRIPTION</h2>
<p>This command outputs the authentication token for an account on a given GitHub host.</p>

<p>Without the <b>--hostname</b> flag, the default host is chosen.</p>

<p>Without the <b>--user</b> flag, the active account for the host is chosen.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The hostname of the GitHub instance authenticated with  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;string&gt;</b></dt> 
<dd>The account to output the token for   </dd>
</dl> <h2>SEE ALSO</h2>
<p><b>gh-auth(1)</b></p>
