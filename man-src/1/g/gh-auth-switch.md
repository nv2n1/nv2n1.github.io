---
title: "gh-auth-switch(1)"
name: "gh-auth-switch"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gh-auth-switch/"
description: "gh-auth-switch – Switch active GitHub account"
---

<p>gh-auth-switch – Switch active GitHub account</p>

 <h2>SYNOPSIS</h2>
<pre><code>gh auth switch [flags]</code></pre><h2>DESCRIPTION</h2>
<p>Switch the active account for a GitHub host.</p>

<p>This command changes the authentication configuration that will be used when running commands targeting the specified GitHub host.</p>

<p>If the specified host has two accounts, the active account will be switched automatically. If there are more than two accounts, disambiguation will be required either through the <b>--user</b> flag or an interactive prompt.</p>

<p>For a list of authenticated accounts you can run <b>gh auth status</b>.</p>

 <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--hostname</b> <b>&lt;string&gt;</b></dt> 
<dd>The hostname of the GitHub instance to switch account for  </dd> 
<dt><b>-u</b>, <b>--user</b> <b>&lt;string&gt;</b></dt> 
<dd>The account to switch to   </dd>
</dl> <h2>EXAMPLE</h2>
<pre># Select what host and account to switch to via a prompt
$ gh auth switch
# Switch to a specific host and specific account
$ gh auth logout --hostname enterprise.internal --user monalisa
</pre>

 <h2>SEE ALSO</h2>
<p><b>gh-auth(1)</b></p>
