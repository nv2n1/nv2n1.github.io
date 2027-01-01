---
title: "gh-auth-logout(1)"
name: "gh-auth-logout"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-auth-logout/"
description: "gh-auth-logout – Log out of a GitHub account"
---

<p>gh-auth-logout – Log out of a GitHub account</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh auth logout [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Remove authentication for a GitHub account.</p>

<p>This command removes the stored authentication configuration for an account. The authentication configuration is only removed locally.</p>

<p>This command does not invalidate authentication tokens.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The hostname of the GitHub instance to log out of  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;string&gt;</b></dt> 
<dd>The account to log out of   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Select what host and account to log out of via a prompt
$ gh auth logout
# Log out of a specific host and specific account
$ gh auth logout --hostname enterprise.internal --user monalisa
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-auth(1)</b></p>
